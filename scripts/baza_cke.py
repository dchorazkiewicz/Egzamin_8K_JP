"""Add transcribed CKE fragments to the continuous exam pages."""
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import posixpath
import re

from bs4 import BeautifulSoup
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
    "styczen-probny": "Egzamin próbny",
    "marzec-probny": "Egzamin próbny",
    "kwiecien-probny": "Egzamin próbny",
    "grudzien-probny": "Egzamin próbny",
    "maj-glowny": "Termin główny",
    "kwiecien-glowny": "Termin główny",
    "czerwiec-glowny": "Termin główny",
    "czerwiec-dodatkowy": "Termin dodatkowy",
    "lipiec-dodatkowy": "Termin dodatkowy",
    "arkusz": "Arkusz CKE", "klucz": "Zasady oceniania CKE", "transkrypcja": "Transkrypcja nagrań CKE",
    "karta-rozwiazan": "Karta rozwiązań CKE", "karta-odpowiedzi": "Karta odpowiedzi CKE",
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


def source_renderer(files, folder):
    def render(body):
        html = templates.filters["md"](body)
        def rebase_image(match):
            target = match[1]
            require(files.get_file_from_path(target) is not None, folder, f"brak grafiki {target}")
            return f'src="{posixpath.relpath(target, folder)}"'

        return Markup(re.sub(r'src="(assets/[\w./-]+)"', rebase_image, html))

    return render


def redirect(files, config, uri, target):
    folder = PurePosixPath(uri).parent
    destination, separator, anchor = target.partition("#")
    href = posixpath.relpath(destination, folder) + "/" + separator + anchor
    files.append(File.generated(config, uri, content=templates.get_template("cke-redirect.html").render(href=href)))


def transpiled_sections(node):
    return [entry for entry in node["sekcje"] if "tresc" in entry]


def full_question(node):
    own = [entry for entry in node["sekcje"] if entry["typ"] == "polecenie"]
    return bool(own) and all(
        "tresc" in entry or entry["status"] == "nie_wystepuje" for entry in own
    ) and all(full_question(child) for child in node["dzieci"])


def walk(node):
    yield node
    for child in node["dzieci"]:
        yield from walk(child)


def source_link(exam, section):
    pdf = "../../" + exam["dokumenty"][section["dokument"]]["pdf"]
    return pdf + (f"#page={section['strony_pdf'][0]}" if section["strony_pdf"] else "")


def fold_previous_explanation(soup, question, card):
    # The previously published HTML remains accessible as editorial material.
    container = question.parent
    footer = container.select_one(".e8-article-source, .e8-m-taskfoot, .e8-en-lesson-links")
    require(footer and footer.parent == container, card.get("id"), "brak odnośników dotychczasowego zadania")
    tail = []
    for sibling in question.next_siblings:
        if sibling == footer:
            break
        tail.append(sibling)
    if not any(getattr(item, "name", None) for item in tail):
        return
    details = soup.new_tag("details")
    details["class"] = ["e8-cke-editorial"]
    summary = soup.new_tag("summary")
    summary.string = "Odpowiedź i wyjaśnienie · dotychczasowe opracowanie"
    details.append(summary)
    footer.insert_before(details)
    for sibling in tail:
        details.append(sibling.extract())


def place_exam_fragments(soup, root, layout, common, render_source):
    last_after = {}
    for item in layout:
        path = item["plik"]
        require(path in common, path, "fragment układu poza manifestem arkusza")
        body = render_source(common.pop(path))
        if target_id := item.get("zastepuje"):
            target = root.find(id=target_id)
            require(target is not None, path, f"brak miejsca w arkuszu: {target_id}")
        else:
            before = "przed_zadaniem" in item
            number = item["przed_zadaniem" if before else "po_zadaniu"]
            anchor = root.find(id=f"zadanie-{number}")
            require(anchor is not None, path, f"brak zadania {number}")
            target = soup.new_tag("section", id=item["id"])
            target["class"] = ["e8-source-text"]
            if before:
                anchor.insert_before(target)
            else:
                last_after.get(number, anchor).insert_after(target)
                last_after[number] = target
        target.clear()
        fragment = soup.new_tag("div")
        fragment["class"] = ["e8-cke-tresc"]
        fragment.append(BeautifulSoup(body, "html.parser"))
        target.append(fragment)


def describe_transcript(soup, root, exam):
    hero = root.select_one(".e8-longread-hero, .e8-m-hero")
    hero.h1.string = f"{LABELS[exam['przedmiot']]} – {LABELS[exam['sesja']].lower()} {exam['rok']}"
    lead = hero.select_one(".e8-longread-lead, .e8-m-herobody > div:first-child > div")
    lead.string = "Arkusz egzaminacyjny i zasady oceniania CKE"
    if overline := hero.select_one(".e8-longread-overline"):
        overline.string = exam["kod_cke"]
    intro = root.select_one(".e8-article-intro p, .e8-en-note, .e8-m-intro")
    if intro:
        intro.string = "Pod każdym poleceniem rozwiń odpowiedź lub przykłady, zasady oceniania i wymagania CKE."
    for link in root.select(".e8-rail-pdf"):
        link.decompose()
    sidebar = root.select_one(".e8-longread-rail-inner, .e8-m-sidebar")
    if sidebar:
        link = soup.new_tag("a", href="#dokumenty-cke")
        link["class"] = ["e8-rail-pdf"]
        link.string = "Dokumenty źródłowe"
        sidebar.append(link)
    if footer := root.select_one(".e8-longread-footer, .e8-m-end"):
        footer.strong.string = "Koniec arkusza"
        footer.p.string = "Spis zadań pozwala wrócić do wybranego polecenia lub klucza CKE."


def render_module_page(files, config, exam, tasks, common):
    page = exam["strona"]
    numbers = {str(task["numer"]) for task in tasks}
    before = {number: [] for number in numbers}
    after = {number: [] for number in numbers}
    ids = {"spis-zadan", "dokumenty-cke", *(f"zadanie-{number}" for number in numbers)}
    for item in exam["uklad_arkusza"]:
        positions = {"przed_zadaniem", "po_zadaniu"} & item.keys()
        require(len(positions) == 1, page, "fragment arkusza musi mieć jedno miejsce w kolejności zadań")
        position = positions.pop()
        number = str(item[position])
        path, anchor = item["plik"], item["id"]
        require(number in numbers and path in common["arkusz"] and anchor not in ids,
                page, f"nieprawidłowe miejsce lub powtórzona kotwica fragmentu {path}")
        ids.add(anchor)
        destination = before if position == "przed_zadaniem" else after
        destination[number].append({"id": anchor, "body": common["arkusz"].pop(path)})

    groups = exam.get("grupy_zadan", {})
    require(groups.keys() <= numbers, page, "grupa przypisana do nieistniejącego zadania")
    navigation = [
        (anchor, title) for anchor, title in (
            ("instrukcja-arkusza", "Instrukcja CKE"), ("lista-lektur", "Lista lektur")
        ) if anchor in ids
    ]
    blocks = []
    for task in tasks:
        number = str(task["numer"])
        require(full_question(task), page, f"niepełne polecenie zadania {number}")
        if group := groups.get(number):
            anchor, title = group["id"], group["tytul"]
            require(anchor not in ids, page, f"powtórzona kotwica grupy {anchor}")
            ids.add(anchor)
            navigation.append((anchor, title))
            blocks.append({"id": anchor, "title": title})
        blocks.extend(before[number])
        blocks.append({"task": task, "nodes": list(walk(task))})
        blocks.extend(after[number])

    html = templates.get_template("cke-polski.html").render(
        exam=exam, tasks=tasks, blocks=blocks, navigation=navigation,
        common={name: fragments.values() for name, fragments in common.items()},
        source_md=source_renderer(files, PurePosixPath(page).with_suffix("").as_posix()),
        source_link=lambda section: source_link(exam, section),
        labels=LABELS, inline_sources=False, replace=True, show_question=False,
    )
    files.append(File.generated(config, page, content=html))
    return [f"zadanie-{task['numer']}" for task in tasks]


def render_session(files, config, exam, tasks, common):
    if exam.get("renderowanie") == "modulowe":
        return render_module_page(files, config, exam, tasks, common)
    page = exam["strona"]
    archive = files.get_file_from_path(f"archiwum/{PurePosixPath(page).name}")
    require(archive is not None, page, "brak dotychczasowego opracowania")
    soup = BeautifulSoup(archive.content_string, "html.parser")
    root = soup.select_one(".e8-longread")
    require(root is not None, page, "brak głównej treści arkusza")
    render_source = source_renderer(files, PurePosixPath(page).with_suffix("").as_posix())
    cards = root.select(".e8-article-card, .e8-m-task, .e8-en-lesson")
    expected = [f"zadanie-{task['numer']}" for task in tasks]
    require([card.get("id") for card in cards] == expected, page, "inna numeracja lub kolejność zadań")
    layout = exam.get("uklad_arkusza", [])
    for task, card in zip(tasks, cards):
        question = card.select_one(".e8-article-question, .e8-m-question, .e8-en-question")
        require(question is not None, page, f"brak treści zadania {task['numer']}")
        fold_previous_explanation(soup, question, card)
        replace = full_question(task) and (bool(layout) or "e8-en-question" not in question["class"])
        rendered = templates.get_template("cke-uzupelnienie.html").render(
            task=task, nodes=list(walk(task)), replace=replace, source_md=render_source,
            source_link=lambda section: source_link(exam, section),
            inline_sources=not layout,
        )
        additions = BeautifulSoup(rendered, "html.parser")
        if replace:
            if audio := question.select_one(".e8-en-editorial-audio"):
                heading = soup.new_tag("summary")
                heading.string = "Autorski tekst do odsłuchu"
                audio.name = "details"
                audio["class"].append("e8-cke-editorial")
                audio.insert(0, heading)
                question.insert_after(audio.extract())
            heading = question.select_one(".e8-article-smalltitle, .e8-m-caption")
            if heading:
                heading.extract()
            question.clear()
            if heading:
                question.append(heading)
            source = additions.select_one(".e8-cke-polecenie")
            if source:
                question.append(source.extract())
        for addition in reversed(list(additions.contents)):
            question.insert_after(addition)
        if layout:
            number = card.select_one(".e8-article-number, .e8-m-titling, .e8-en-lesson-heading")
            number.h3.string = f"Zadanie {task['numer']}."
            for label in number.select("small, .e8-en-lesson-subtitle, .e8-m-kicker"):
                label.decompose()
            for link in card.select('a[href^="../../pdf/"]'):
                link.decompose()
    if layout:
        place_exam_fragments(soup, root, layout, common["arkusz"], render_source)
        describe_transcript(soup, root, exam)
    notice = templates.get_template("cke-wspolne.html").render(
        exam=exam, common={name: fragments.values() for name, fragments in common.items()},
        source_md=render_source, labels=LABELS,
    )
    hero = root.select_one(".e8-longread-hero, .e8-m-hero")
    if hero:
        hero.insert_after(BeautifulSoup(notice, "html.parser"))
    else:
        root.insert(0, BeautifulSoup(notice, "html.parser"))
    script = str(soup.find("script") or "")
    files.append(File.generated(config, page, content=script + "\n" + str(root)))
    files.remove(archive)
    return expected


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
    sources = [(entry["dokument"], entry["plik"]) for entry in sections if "tresc" in entry]
    require(len(sources) == len(set(sources)), owner, "ten sam plik przypisano do kilku sekcji dokumentu")
    questions = {entry["plik"] for entry in sections
                 if entry["typ"] == "polecenie" and entry["dokument"] == "arkusz" and "tresc" in entry}
    recordings = {entry["plik"] for entry in sections
                  if entry["dokument"] == "transkrypcja" and "tresc" in entry}
    require(not questions & recordings, owner, "polecenie i zapis nagrania wskazują ten sam plik")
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
        archive = files.get_file_from_path(f"archiwum/{PurePosixPath(exam['strona']).name}")
        exam["ma_material_archiwalny"] = exam.get("renderowanie") == "modulowe" and archive is not None
        order = exam["zadania"]
        require(bool(order) and len(order) == len(set(order)), path, "brak zadań lub powtórzona numeracja")
        tasks = [read_node(inside(folder, f"zadania/{n}"), "zadanie.yml", exam, ids, f"{session}/zadania/{n}/") for n in order]
        require(sum(task["punkty"] for task in tasks) == exam["suma_punktow"], path, "suma punktów różni się od zadań")
        for task in tasks:
            children = [child for child in task["dzieci"] if child["typ"] == "podpunkt"]
            if children and all(child.get("punkty") is not None for child in children):
                require(sum(child["punkty"] for child in children) == task["punkty"], path, f"zła punktacja podpunktów {task['numer']}")
            if exam["status"] == "zweryfikowano":
                require(all(entry["status"] in ("zweryfikowano", "nie_wystepuje")
                            for node in walk(task) for entry in node["sekcje"]),
                        path, f"zadanie {task['numer']} ma niesprawdzoną sekcję")
        common = {}
        for name, document in exam["dokumenty"].items():
            pdf = inside(Path(config.docs_dir), document["pdf"])
            require(pdf.is_file() and sha256(pdf.read_bytes()).hexdigest() == document["sha256"], path, f"brak PDF-u lub inna suma SHA256: {pdf}")
            coverage = document["pokrycie"]
            require(list(coverage) == list(range(1, document["liczba_stron"]+1)), path, f"niepełny manifest stron dokumentu {name}")
            shared = {}
            for page in coverage.values():
                require(page["status"] in STATUSES, path, f"nieznany status strony {name}")
                if exam["status"] == "zweryfikowano":
                    complete = page["status"] == "zweryfikowano" and bool(page["fragmenty"])
                    empty = page["status"] == "nie_wystepuje" and bool(page.get("uwaga"))
                    require(complete or empty, path, f"niezweryfikowana strona dokumentu {name}")
                for item in page["fragmenty"]:
                    relative = item["plik"]
                    fragment = inside(folder, relative)
                    require(fragment.is_file(), fragment, "brak fragmentu wskazanego w manifeście")
                    if relative.startswith("cke/"):
                        shared.setdefault(relative, fragment.read_text(encoding="utf-8"))
            common[name] = shared
        anchors = render_session(files, config, exam, tasks, common)
        if not exam["ma_material_archiwalny"]:
            redirect(files, config, exam["archiwum"] + "index.html", exam["url"])
        for task, anchor in zip(tasks, anchors):
            for node in walk(task):
                redirect(files, config, node["url"] + "index.html", exam["url"] + "#" + anchor)
        for name in exam["dokumenty"]:
            redirect(files, config, f"{session}/dokumenty/{name}/index.html", exam["url"] + "#dokumenty-cke")
        index.append({"id": exam["id"], "url": exam["url"], "plik": path.relative_to(ROOT).as_posix(),
                      "status": exam["status"], "zadania": [node_index(task) for task in tasks]})
    files.append(File.generated(config, "indeks-cke.json", content=json.dumps(
        {"wersja_schematu": 1, "egzaminy": index}, ensure_ascii=False, indent=2
    ) + "\n"))
    return files
