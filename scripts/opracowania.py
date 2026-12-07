"""Build study pages and catalog links from the subject/year content tree."""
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
TEMPLATES = ROOT / "templates"
TASK_TEMPLATES = {
    "jezyk-polski": "zadanie-polski.html",
    "matematyka": "zadanie-matematyka.html",
    "jezyk-angielski": "zadanie-angielski.html",
}
PDF_FIELDS = {
    "arkusz": "pdf_arkusza",
    "klucz": "pdf_klucza",
    "transkrypcja": "pdf_transkrypcji",
}

environment = Environment(
    loader=FileSystemLoader(TEMPLATES), autoescape=True, undefined=StrictUndefined,
    trim_blocks=True, lstrip_blocks=True,
)
environment.filters["markdown"] = lambda value: Markup(markdown(value))


def read_yaml(path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise PluginError(f"{path}: {exc}") from exc


def read_materials(path, tasks):
    if not path.exists():
        return {}
    header, separator, body = path.read_text(encoding="utf-8").removeprefix("---\n").partition("\n---\n")
    if not separator:
        raise PluginError(f"{path}: brakuje metadanych YAML materiałów")
    parts = re.split(r"^## ([-\w]+)[ \t]*$", body, flags=re.MULTILINE)
    bodies = dict(zip(parts[1::2], parts[2::2]))
    metadata = yaml.safe_load(header)["materialy"]
    ids = {item["id"] for item in metadata}
    if ids != bodies.keys() or len(ids) != len(metadata) or len(bodies) != len(parts[1::2]):
        raise PluginError(f"{path}: identyfikatory materiałów muszą być unikalne i zgodne z nagłówkami")
    published = {}
    for item in metadata:
        number = item["zadanie"]
        if number not in tasks:
            raise PluginError(f"{path}: materiał {item['id']} odsyła do nieistniejącego zadania {number}")
        if item["status"] == "opublikowany":
            published.setdefault(number, []).append({**item, "tresc": bodies[item["id"]].strip()})
    return published


def render_exam(arkusz, answers, materials, site_path):
    blocks = {
        "instrukcja-arkusza": arkusz.get("instrukcja", ""),
        "lista-lektur": arkusz.get("lista_lektur", ""),
    }
    for key, source in arkusz["teksty"].items():
        html = source["html"]
        html = re.sub(r"<section\b(?![^>]*\bid=)([^>]*)>",
                      lambda m: f'<section id="{key}"{m[1]}>', html, count=1)
        blocks[key] = html

    def layout_block(match):
        name, start, end = match.groups()
        if name != "spis":
            return blocks[name]
        numbers = arkusz["zadania"]
        first = int(start) if start else min(numbers)
        last = int(end) if end else max(numbers)
        links = "".join(
            f'<a href="#zadanie-{number}">{number:02d}</a>'
            for number in numbers if first <= number <= last
        )
        return f'<div class="e8-rail-numbers">{links}</div>'

    def layout(html):
        return Markup(re.sub(r"\{\{([-\w]+)(?::(\d+)-(\d*))?\}\}", layout_block, html))

    def pdf(kind):
        return posixpath.relpath(arkusz[PDF_FIELDS[kind]], start=site_path)

    return environment.get_template("arkusz.html").render(
        arkusz=arkusz, rozwiazania=answers, materialy=materials, uklad=layout, pdf=pdf,
        szablon_zadania=TASK_TEMPLATES[arkusz["przedmiot"]],
    )


def on_files(files, *, config):
    catalog = {}
    comparisons = {}
    modular = set()
    for path in sorted(CONTENT.glob("*/*/*/egzamin.yml")):
        exam = read_yaml(path)
        if exam.get("renderowanie") != "modulowe":
            continue
        modular.add(path.parent)
        pdf = exam["dokumenty"]["arkusz"]["pdf"]
        exam_stem = PurePosixPath(pdf).stem
        catalog[exam_stem] = {
            "url": "../" + PurePosixPath(exam["strona"]).with_suffix("").as_posix() + "/",
            "title": "Czytaj opracowanie →",
            "aria": f"Opracowanie · język polski · {exam['sesja']} · {exam['rok']}",
        }
        # The comparison view has its own legacy data and entry point.
        answers_path = path.parent.with_suffix(".rozwiazania.yml")
        if answers_path.is_file():
            compared = [answer["widok_porownawczy"] for answer in read_yaml(answers_path)["zadania"].values()
                        if "widok_porownawczy" in answer]
            if compared:
                comparisons[exam_stem] = compared
    for path in sorted(CONTENT.glob("*/*/*.arkusz.yml")):
        stem = path.name.removesuffix(".arkusz.yml")
        if path.parent / stem in modular:
            continue
        arkusz = read_yaml(path)
        if (arkusz["przedmiot"], str(arkusz["rok"]), arkusz["sesja"]) != (path.parent.parent.name, path.parent.name, stem):
            raise PluginError(f"{path}: przedmiot, rok i sesja muszą odpowiadać ścieżce pliku")
        tasks = arkusz["zadania"]
        answers = read_yaml(path.with_name(f"{stem}.rozwiazania.yml"))["zadania"]
        if not tasks or tasks.keys() != answers.keys():
            raise PluginError(f"{path}: zadania i rozwiązania muszą mieć te same numery")
        for task in tasks.values():
            if not set(task.get("teksty", [])) <= arkusz["teksty"].keys():
                raise PluginError(f"{path}: zadanie odsyła do nieistniejącego tekstu")
        pdfs = [arkusz["pdf_arkusza"], arkusz["pdf_klucza"]]
        if "pdf_transkrypcji" in arkusz:
            pdfs.append(arkusz["pdf_transkrypcji"])
        for pdf in pdfs:
            if files.get_file_from_path(pdf) is None:
                raise PluginError(f"{path}: brakuje PDF-u {pdf}")
        page = arkusz["strona"]
        exam_stem = PurePosixPath(arkusz["pdf_arkusza"]).stem
        if files.get_file_from_path(page) is not None or exam_stem in catalog:
            raise PluginError(f"{path}: powtórzona strona lub przypisanie arkusza")
        materials = read_materials(path.with_name(f"{stem}.materialy.md"), tasks)
        content = render_exam(arkusz, answers, materials, PurePosixPath(page).with_suffix("").as_posix())
        archive = f"archiwum/{PurePosixPath(page).name}"
        notice = (
            '<p class="e8-cke-notice"><strong>Archiwum opracowania.</strong> '
            'Treść redakcyjna wymaga kontroli według nowego standardu CKE. '
            f'<a href="../../{PurePosixPath(page).with_suffix("").as_posix()}/">Przejdź do nowego spisu zadań</a>.</p>'
        )
        files.append(File.generated(
            config, archive, content="---\nsearch:\n  exclude: true\n---\n\n" + notice + "\n\n" + content,
        ))
        compared_tasks = [
            solution["widok_porownawczy"] for solution in answers.values()
            if "widok_porownawczy" in solution
        ]
        if compared_tasks:
            comparisons[exam_stem] = compared_tasks
        button = arkusz.get("przycisk", {})
        catalog[exam_stem] = {
            "url": "../" + PurePosixPath(page).with_suffix("").as_posix() + "/",
            "title": button.get("etykieta", "Czytaj opracowanie →"),
            "aria": button.get("opis", f"Opracowanie · {arkusz['przedmiot'].replace('-', ' ')} · {arkusz['sesja'].replace('-', ' ')} · {arkusz['rok']}"),
        }
    files.append(File.generated(
        config, "javascripts/e8-opracowania.js",
        content="window.e8Opracowania = " + json.dumps(catalog, ensure_ascii=False) + ";\n",
    ))
    files.append(File.generated(
        config, "javascripts/e8-widok-porownawczy.js",
        content="window.e8WidokPorownawczy = " + json.dumps(comparisons, ensure_ascii=False) + ";\n",
    ))
    return files
