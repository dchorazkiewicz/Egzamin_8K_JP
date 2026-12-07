"""Load modular CKE data and render session, task, and document pages."""
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import posixpath
import re

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown import markdown
from markupsafe import Markup
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File
import yaml


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
STATUSES = ("oczekuje", "przepisano", "zweryfikowano", "nie_wystepuje", "ograniczenie_prawne")
LABELS = {
    "jezyk-polski": "Język polski", "matematyka": "Matematyka", "jezyk-angielski": "Język angielski",
    "styczen-probny": "Egzamin próbny", "maj-glowny": "Termin główny", "czerwiec-dodatkowy": "Termin dodatkowy",
    "arkusz": "Arkusz CKE", "klucz": "Zasady oceniania CKE", "transkrypcja": "Transkrypcja nagrań CKE",
}

templates = Environment(
    loader=FileSystemLoader(ROOT / "templates"), autoescape=True, undefined=StrictUndefined,
    trim_blocks=True, lstrip_blocks=True,
)
templates.filters["md"] = lambda value: Markup(markdown(value, extensions=["tables", "footnotes", "md_in_html"]))


def require(condition, path, message):
    if not condition:
        raise PluginError(f"{path}: {message}")


def load(path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise PluginError(f"{path}: {exc}") from exc


def inside(folder, name):
    path = (folder / name).resolve()
    require(path.is_relative_to(folder.resolve()), folder, f"ścieżka poza danymi: {name}")
    return path


def add_page(files, config, uri, template, title, **values):
    require(files.get_file_from_path(uri) is None, uri, "powtórzony adres")
    source = PurePosixPath(uri)
    folder = (source.parent if source.name == "index.md" else source.with_suffix("")).as_posix()
    relative = lambda target: posixpath.relpath(target.rstrip("/"), folder) + ("/" if target.endswith("/") else "")

    def render_source(body):
        def rebase_image(match):
            alt, target = match.groups()
            require(files.get_file_from_path(target) is not None, uri, f"brak grafiki {target}")
            return f"![{alt}]({relative(target)})"

        body = re.sub(r"!\[([^\]]*)\]\((assets/[\w./-]+)\)", rebase_image, body)
        return templates.filters["md"](body)

    content = templates.get_template(template).render(title=title, rel=relative, source_md=render_source, **values)
    metadata = yaml.safe_dump({"title": title}, allow_unicode=True)
    files.append(File.generated(config, uri, content=f"---\n{metadata}---\n\n{content}"))


def read_sections(entries, owner, exam):
    for entry in entries:
        status = entry["status"]
        document = entry["dokument"]
        require(status in STATUSES and document in exam["dokumenty"], owner, "nieznany status lub dokument")
        pages = entry["strony_pdf"]
        count = exam["dokumenty"][document]["liczba_stron"]
        require(pages == sorted(set(pages)) and all(1 <= p <= count for p in pages), owner, "błędny zakres stron PDF")
        if status == "zweryfikowano":
            require(bool(entry.get("kontrola")), owner, "brak zapisu kontroli zweryfikowanej sekcji")
        if status == "ograniczenie_prawne":
            require(bool(entry.get("opis")) and bool(pages), owner, "brak zakresu ograniczenia prawnego")
        if status in ("przepisano", "zweryfikowano"):
            require(bool(pages) and bool(entry.get("plik")), owner, "brak pliku lub stron transkrypcji")
            path = inside(owner, entry["plik"])
            require(path.is_file(), path, "brak treści sekcji CKE")
            entry["tresc"] = path.read_text(encoding="utf-8")
        elif entry.get("plik"):
            path = inside(owner, entry["plik"])
            require(path.is_file(), path, "brak wskazanego pliku sekcji CKE")


def read_materials(owner, target, ids):
    materials = []
    for path in sorted((owner / "autorskie").glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        front, sep, body = raw.removeprefix("---\n").partition("\n---\n")
        require(raw.startswith("---\n") and bool(sep), path, "brak front matter YAML")
        data = yaml.safe_load(front)
        require(data["cel"] == target and data["id"] not in ids, path, "powtórzony identyfikator lub błędny cel")
        require(data["status"] in ("roboczy", "do_weryfikacji", "opublikowany"), path, "nieznany status materiału")
        ids.add(data["id"])
        materials.append(dict(data, tresc=body.strip(), plik=path.relative_to(ROOT).as_posix()))
    return sorted(materials, key=lambda item: (item.get("kolejnosc", 0), item["id"]))


def read_node(owner, name, exam, ids, url, parent=None):
    data = load(owner / name)
    require(data["id"] not in ids and data.get("rodzic") == parent, owner, "powtórzony identyfikator lub błędny rodzic")
    ids.add(data["id"])
    sections = data["sekcje"]
    read_sections(sections, owner, exam)
    data.update(url=url, plik=(owner / name).relative_to(ROOT).as_posix())
    data["materialy"] = read_materials(owner, data["id"], ids)
    data["dzieci"] = []
    for group, filename in (("podpunkty", "zadanie.yml"), ("tematy", "temat.yml")):
        order = data.get(group, [])
        require(len(order) == len(set(order)), owner, f"powtórzone {group}")
        for child in order:
            folder = inside(owner, f"{group}/{child}")
            data["dzieci"].append(read_node(folder, filename, exam, ids, url + f"{group}/{child}/", data["id"]))
    return data


def node_index(node):
    return {
        "id": node["id"], "typ": node["typ"], "url": node["url"], "plik": node["plik"],
        "rodzic": node.get("rodzic"), "punkty": node.get("punkty"),
        "sekcje": [{k: v for k, v in block.items() if k != "tresc"} for block in node["sekcje"]],
        "dzieci": [node_index(child) for child in node["dzieci"]],
        "zaleznosci": node.get("powiazania", []),
        "materialy": [{k: item[k] for k in ("id", "typ", "plik", "status")} for item in node["materialy"]],
    }


def on_files(files, *, config):
    ids, index = set(), []
    for path in sorted(CONTENT.glob("*/*/*/egzamin.yml")):
        folder = path.parent
        exam = load(path)
        require(exam["id"] == folder.relative_to(CONTENT).as_posix() and exam["id"] not in ids, path, "błędny identyfikator egzaminu")
        expected = "/".join((exam["przedmiot"], str(exam["rok"]), exam["sesja"]))
        require(exam["id"] == expected and exam["wersja_schematu"] == 1, path, "metadane nie odpowiadają ścieżce lub schematowi")
        ids.add(exam["id"])
        session = PurePosixPath(exam["strona"]).with_suffix("").as_posix()
        exam.update(url=session + "/", archiwum=f"archiwum/{PurePosixPath(session).name}/",
                    tytul=f"{LABELS[exam['przedmiot']]} {exam['rok']} · {LABELS.get(exam['sesja'], exam['sesja'])}")
        order = exam["zadania"]
        require(bool(order) and len(order) == len(set(order)), path, "brak zadań lub powtórzona numeracja")
        tasks = [read_node(inside(folder, f"zadania/{n}"), "zadanie.yml", exam, ids, f"{session}/zadania/{n}/") for n in order]
        require(sum(task["punkty"] for task in tasks) == exam["suma_punktow"], path, "suma punktów różni się od zadań")
        for task in tasks:
            children = [child for child in task["dzieci"] if child["typ"] == "podpunkt"]
            if children and all(child.get("punkty") is not None for child in children):
                require(sum(child["punkty"] for child in children) == task["punkty"], path, f"zła punktacja podpunktów {task['numer']}")
        add_page(files, config, exam["strona"], "cke-sesja.html", exam["tytul"], exam=exam, zadania=tasks, labels=LABELS)
        for i, task in enumerate(tasks):
            prev = tasks[i-1] if i else None
            following = tasks[i+1] if i+1 < len(tasks) else None

            def render_task(node, parent=None):
                title = f"{'Temat' if node['typ'] == 'temat' else 'Zadanie'} {node['numer']} · {exam['tytul']}"
                add_page(files, config, node["url"]+"index.md", "cke-zadanie.html", title,
                         exam=exam, zadanie=node, parent=parent, previous=prev, following=following, labels=LABELS)
                for child in node["dzieci"]:
                    render_task(child, node)

            render_task(task)
        for name, document in exam["dokumenty"].items():
            pdf = inside(Path(config.docs_dir), document["pdf"])
            require(pdf.is_file() and sha256(pdf.read_bytes()).hexdigest() == document["sha256"], path, f"brak PDF-u lub inna suma SHA256: {pdf}")
            coverage = document["pokrycie"]
            require(list(coverage) == list(range(1, document["liczba_stron"]+1)), path, f"niepełny manifest stron dokumentu {name}")
            seen = set()
            pages = []
            for number, page in coverage.items():
                require(page["status"] in STATUSES, path, f"nieznany status strony {name} {number}")
                blocks = []
                for item in page["fragmenty"]:
                    relative = item["plik"]
                    if relative not in seen:
                        fragment = inside(folder, relative)
                        require(fragment.is_file(), fragment, "brak fragmentu wskazanego w manifeście")
                        blocks.append(fragment.read_text(encoding="utf-8"))
                        seen.add(relative)
                pages.append(dict(page, numer=number, tresci=blocks))
            add_page(files, config, f"{session}/dokumenty/{name}/index.md", "cke-dokument.html",
                     f"{LABELS[name]} · {exam['tytul']}", exam=exam, dokument=document, strony=pages)
        index.append({"id": exam["id"], "url": exam["url"], "plik": path.relative_to(ROOT).as_posix(),
                      "status": exam["status"], "zadania": [node_index(task) for task in tasks]})
    files.append(File.generated(config, "indeks-cke.json", content=json.dumps(
        {"wersja_schematu": 1, "egzaminy": index}, ensure_ascii=False, indent=2
    ) + "\n"))
    return files
