"""Independent literature dashboard. Read CKE modules, not editorial summaries."""
from pathlib import Path, PurePosixPath
import json
import re
from collections import Counter, defaultdict
from urllib.parse import quote

import yaml
from bs4 import BeautifulSoup
from markdown import markdown
from mkdocs.structure.files import File

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "analizy/jezyk-polski"
CONTENT = ROOT / "content/jezyk-polski"
PAGE = "analizy-jezyk-polski/"
TECH = re.compile(r"instruk|lista-lektur|metryka|zaznacz|popraw|przenies|karta|brudnopis|miejsce|tabela|oznacze|okladka|stopka|stron[ay]-\d|etykieta|informacje-techniczne|kolejne-zadania")
# A character or a common noun may share the title. Require title context.
AMBIGUOUS = {"zemsta", "artysta", "balladyna", "latarnik", "switezianka", "hobbit",
             "dziady", "potop", "krzyzacy", "dar", "rota", "katarynka", "maly-ksiaze",
             "kopciuszek", "mikolajek"}
SLUGS = { "kajko-i-kokosz-szkola-latania": "kajko-i-kokosz" }
SOURCE_URL = "https://github.com/dchorazkiewicz/Egzamin_8K_JP/blob/main/"
ANSWER_KINDS = {"przyklady", "przyklad", "rozwiazania", "rozwiazanie", "odpowiedz"}
EXAMPLE_KINDS = {"przyklady", "przyklad"}
EXAMPLE_HEADING = re.compile(
    r"^(?:\d+(?:\.\d+)*\.\s+)?przykładow\w*\s+(?:ocenion\w*\s+)?"
    r"(?:odpowied\w*|rozwiązani\w*|wypracowani\w*)\b", re.I
)
SCORE = re.compile(r"\bocenion\w*\s+na\s+(\d+)\s+(?:pkt\b|punkt\w*)", re.I)
LIST_ITEM = re.compile(r"^ {0,3}[-+*•]\s+")
COMPONENT = re.compile(r"^(?:Zdjęcie numer|Element graficzny)\s*:", re.I)
ANSWER_TITLE = re.compile(r"^Tytuł (?:lektury(?: obowiązkowej)?|utworu)\s*:", re.I)
ESSAY_CRITERION = re.compile(r"^\s*\*\*([1-8])\. [^\n]+?:\*\*\s*(\d+)\s+pkt\b", re.M)


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def boundary(pattern):
    return r"(?<!\w)(?:" + pattern + r")(?!\w)"


def scan_text(raw):
    soup = BeautifulSoup(markdown(raw, extensions=["tables", "md_in_html"]), "html.parser")
    for tag in soup(["script", "style"]):
        tag.decompose()
    marked = [x.get_text(" ", strip=True) for x in soup.select("em,i,cite")]
    for image in soup.find_all("img"):
        alt = image.get("alt", "")
        if re.match(r"^Okładk\w*\s*:", alt, re.I):
            # Cover captions separate author and title with commas.
            marked.extend(re.split(r",|\boraz\b|[()]", alt.split(":", 1)[1]))
        image.replace_with(" " + alt + " ")
    plain = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
    marked += re.findall(r'„([^”]{1,140})”|«([^»]{1,140})»|"([^"]{1,140})"', plain)
    marked = [("".join(x) if isinstance(x, tuple) else x).strip(" .,:;„”«»\"") for x in marked]
    # Keep whole text for explicit mention detection. Remove isolated marked titles
    # for character matching so a title alone does not count as a character.
    return plain, marked


def compile_dictionary():
    works = load(ANALYSIS / "klasyfikacja/slownik-literatury.yml")["utwory"]
    for w in works:
        w["title_re"] = re.compile(boundary(w["pattern"]), re.I)
        w["exact_re"] = re.compile(r"^(?:" + w["pattern"] + r")$", re.I)
        # Title context near a literal name. No ordinary prose / character-only hits.
        w["context_re"] = re.compile(
            r"(?:tytuł(?:\s+(?:lektury|utworu|dzieła|książki|powieści|dramatu|obowiązkowej))*\s*[:–-]\s*|"
            r"(?:lektur\w*|utwor\w*|powieś[ćc]\w*|dramat\w*|opowiadani\w*|komedi\w*|"
            r"książk\w*|tytuł\w*|spektakl\w*|film\w*)\s+(?:pt\.?\s*)?[„\"«]?)"
            + boundary(w["pattern"]), re.I)
        for p in w["postacie"]:
            p["re"] = re.compile(boundary(p["pattern"]))
    return works


def find_titles(plain, marked, works):
    hits = set()
    for w in works:
        explicit = any(w["exact_re"].fullmatch(s) for s in marked)
        # Standalone key fields (e.g. bare title after a heading).
        standalone = w["exact_re"].fullmatch(plain.strip(" .,:;„”«»\""))
        if explicit or standalone or w["context_re"].search(plain) or (
            w["id"] not in AMBIGUOUS and w["title_re"].search(plain)
        ):
            hits.add(w["id"])
    return hits


def find_characters(parts, works, context):
    found = set()
    for plain, marked in parts:
        # Only names which are not also marked as a title in this occurrence.
        s = plain
        for w in works:
            for title in marked:
                if w["exact_re"].fullmatch(title):
                    s = re.sub(re.escape(title), " ", s, count=1)
        for w in works:
            for p in w["postacie"]:
                if (not p["context"] or w["id"] in context) and p["re"].search(s):
                    found.add(w["id"] + "::" + p["name"])
    return found


def node_sections(owner, task):
    """Yield source sections with their original task, subquestion or topic."""
    manifests = sorted(set(owner.rglob("zadanie.yml")) | set(owner.rglob("temat.yml")))
    for meta in manifests:
        data = task if meta == owner / "zadanie.yml" else load(meta)
        for entry in data.get("sekcje", []):
            if entry.get("status") == "nie_wystepuje":
                continue
            yield data["id"], data.get("punkty") or task["punkty"], meta.parent, entry


def example_blocks(raw):
    """Keep the heading and line of each scored group or recognizable variant."""
    lines = raw.splitlines()
    start = 0
    score = None
    heading = None
    body = []
    variant_kind = None
    for index, line in enumerate(lines):
        prefix = BeautifulSoup(line.split("<br", 1)[0], "html.parser").get_text(" ") if "<" in line else line
        prefix = prefix.strip(" *#_\t")
        is_heading = bool(EXAMPLE_HEADING.match(prefix)) and len(prefix) < 150
        list_item = bool(LIST_ITEM.match(line))
        initial = LIST_ITEM.sub("", line).strip(" _*")
        kind = None
        if COMPONENT.match(initial):
            kind = "component"
        elif ANSWER_TITLE.match(initial):
            kind = "title"
        elif list_item:
            kind = "list"
        new_variant = kind and (kind == variant_kind or (heading and not any(s.strip() for s in body)))
        if is_heading or new_variant:
            if any(s.strip() for s in body):
                yield start + 1, index, heading, score, "\n".join(body)
            start = index
            body = []
            variant_kind = None
        if is_heading:
            heading = prefix
            match = SCORE.search(prefix)
            score = int(match.group(1)) if match else None
        else:
            if kind and not any(s.strip() for s in body):
                variant_kind = kind
            body.append(line)
    if any(s.strip() for s in body):
        yield start + 1, len(lines), heading, score, "\n".join(body)


def collect_sections(owner, task, works):
    sources = []
    for unit, maximum, directory, entry in node_sections(owner, task):
        kind, document = entry["typ"], entry["dokument"]
        if document not in {"arkusz", "klucz"}:
            continue
        path = (directory / entry["plik"]) if entry.get("plik") else None
        raw = path.read_text(encoding="utf-8") if path and path.is_file() else ""
        blocks = list(example_blocks(raw)) if kind in EXAMPLE_KINDS else []
        if not blocks:
            blocks = [(1, len(raw.splitlines()), None, None, raw)]
        relative = path.relative_to(ROOT).as_posix() if path else None
        for line, end, heading, score, excerpt in blocks:
            plain, marked = scan_text(excerpt)
            heading = heading or entry.get("naglowek")
            criteria = []
            if score is None and kind in EXAMPLE_KINDS and heading:
                match = SCORE.search(heading)
                score = int(match.group(1)) if match else None
            if score is None and kind in EXAMPLE_KINDS and "/temat-" in unit:
                marks = ESSAY_CRITERION.findall(excerpt)
                if [int(number) for number, _ in marks] == list(range(1, 9)):
                    criteria = [int(points) for _, points in marks]
                    score = sum(criteria)
            role = "polecenie" if document == "arkusz" else "kryteria"
            if document == "klucz":
                if kind in EXAMPLE_KINDS:
                    role = "przyklad_bez_oceny"
                    if score == 0:
                        role = "przyklad_zero"
                    elif score == maximum:
                        role = "przyklad_pelny"
                    elif score is not None and score < maximum:
                        role = "przyklad_czesciowy"
                    elif score is None and COMPONENT.match(plain):
                        role = "przyklad_skladnik"
                elif kind in ANSWER_KINDS:
                    role = "rozwiazanie"
                elif kind == "wymagania":
                    role = "wymagania"
            sources.append({"unit": unit, "type": kind, "document": document, "role": role,
                            "heading": heading, "status": entry.get("status"),
                            "path": relative, "line": line, "end_line": end, "pages": entry.get("strony_pdf", []),
                            "variant": entry.get("wersja") or entry.get("wariant"),
                            "points": score, "maximum": maximum, "criterion_points": criteria, "text": plain,
                            "url": SOURCE_URL + quote(relative) + f"#L{line}" if relative else None,
                            "works": sorted(find_titles(plain, marked, works)), "marked": marked})
    return sources


def build_data():
    works = compile_dictionary()
    work_ids = {w["id"] for w in works}
    exams, tasks, source_tasks = [], [], []
    section_counts = Counter()
    for manifest in sorted(CONTENT.glob("*/*/egzamin.yml")):
        d = load(manifest)
        folder = manifest.parent
        exam_id = str(d["id"])
        year = int(d["rok"])
        session = str(d["sesja"])
        base_url = "../" + PurePosixPath(d["strona"]).with_suffix("").as_posix() + "/"
        starts = {}
        main = []
        for b in d.get("uklad_arkusza", []):
            if "przed_zadaniem" not in b:
                continue
            slug = PurePosixPath(b["plik"]).stem
            if TECH.search(slug):
                continue
            wid = SLUGS.get(slug, slug)
            starts[int(b["przed_zadaniem"])] = wid if wid in work_ids else None
            if wid in work_ids:
                main.append({"work": wid, "url": base_url + "#" + b["id"]})
        exams.append({"id": exam_id, "year": year, "session": session,
                      "kind": session.rsplit("-", 1)[-1],
                      "label": session.replace("-", " "), "url": base_url,
                      "main": main, "tasks": len(d["zadania"]),
                      "documents": {kind: {"url": "../" + doc["pdf"], "sha256": doc.get("sha256")}
                                    for kind, doc in d["dokumenty"].items() if doc.get("pdf")}})
        ctx = None
        for n in d["zadania"]:
            num = int(n)
            if num in starts:
                ctx = starts[num]
            owner = folder / "zadania" / str(n).zfill(2)
            # Metadata number is the actual anchor (no padded 01).
            meta = load(owner / "zadanie.yml")
            sources = collect_sections(owner, meta, works)
            title_hits = defaultdict(set, polecenie=set(), klucz=set())
            for source in sources:
                title_hits[source["role"]].update(source["works"])
                if source["document"] == "klucz" and source["type"] in ANSWER_KINDS:
                    title_hits["klucz"].update(source["works"])
            required = title_hits.get("wymagania", set())
            context = required if len(required) == 1 else {ctx} if ctx else set()
            people = defaultdict(set, polecenie=set(), klucz=set())
            evidence = []
            for source in sources:
                # Context is separate from the titles explicitly named in each example.
                work_context = set(source["works"]) or context
                source["work_context"] = sorted(work_context)
                source["people"] = sorted(find_characters([(source["text"], source.pop("marked"))], works, work_context))
                people[source["role"]].update(source["people"])
                if source["document"] == "klucz" and source["type"] in ANSWER_KINDS:
                    people["klucz"].update(source["people"])
                contextual_works = sorted(required) if source["role"] == "przyklad_skladnik" and len(required) == 1 and not source["works"] else []
                if source["works"] or source["people"] or contextual_works:
                    fields = ("unit", "role", "type", "works", "people", "points", "maximum", "url")
                    evidence.append({**{key: source[key] for key in fields}, "contextual_works": contextual_works})
            section_counts.update(document for document, _, _, _ in {
                (s["document"], s["unit"], s["type"], s["path"]) for s in sources
            })
            identity = {"id": meta["id"], "exam": exam_id, "n": num,
                        "url": base_url + "#zadanie-" + str(meta["numer"])}
            tasks.append({**identity, "titles": {role: sorted(v) for role, v in title_hits.items()},
                          "people": {role: sorted(v) for role, v in people.items()}, "evidence": evidence})
            source_tasks.append({**identity, "main_work": ctx, "sections": sources})
    exam_by_id = {e["id"]: e for e in exams}
    groups = load(ANALYSIS / "klasyfikacja/tematy-v0.1.yml")["grupy"]
    topics = []
    for path in sorted((ANALYSIS / "obserwacje/tematy").glob("*.yml")):
        for t in load(path)["rekordy"]:
            eid = "jezyk-polski/" + t["sesja"]
            if eid not in exam_by_id:
                continue
            topics.append({"id": t["id"], "exam": eid, "form": t["forma"],
                           "kind": t["rodzaj"], "description": t["opis"],
                           "groups": [g["id"] for g in groups if set(g["etykiety"]) & set(t["etykiety_otwarte"])],
                           "url": exam_by_id[eid]["url"] + "#zadanie-" + str(t["zadanie"])})
    scenes = load(ANALYSIS / "macierze/sceny-literackie.yml")["rekordy"]
    # Map source URLs from the curated bank to the local, deployed session IDs.
    url_map = {e["url"].split("/")[-2]: e["id"] for e in exams}
    for scene in scenes:
        for proof in scene["dowody_cke"]:
            slug = "polski-" + proof["sesja"]
            proof["exam"] = url_map.get(slug)
            proof["url"] = "../opracowania/" + slug + "/#zadanie-" + proof["zadanie"].split(".")[0]
    coded_examples = {}
    for path in sorted((ANALYSIS / "obserwacje/przyklady-cke").rglob("*.yml")):
        for record in load(path)["rekordy"]:
            source = record.get("zrodlo", {})
            key = (source.get("plik"), source.get("pozycja"))
            if all(key):
                coded_examples[key] = record
    return {"schema_version": 2, "years": sorted({e["year"] for e in exams}), "exams": exams,
            "tasks": tasks, "sections": sum(section_counts.values()), "section_counts": dict(section_counts),
            "source_tasks": source_tasks, "coded_examples": list(coded_examples.values()),
            "works": [{"id": w["id"], "title": w["tytul"],
                       "people": [{"id": w["id"] + "::" + p["name"], "name": p["name"]}
                                  for p in w["postacie"]]} for w in works],
            "groups": [{"id": g["id"], "name": g["nazwa"], "axis": g["os"]} for g in groups],
            "topics": topics, "scenes": scenes}


def on_files(files, *, config):
    data = build_data()
    sources = {"schema_version": data["schema_version"], "exams": data["exams"], "tasks": data.pop("source_tasks"),
               "coded_examples": data.pop("coded_examples"), "topics": data["topics"], "scenes": data["scenes"]}
    files.append(File.generated(config, PAGE + "zrodla.json",
                                content=json.dumps(sources, ensure_ascii=False, separators=(",", ":"))))
    files.append(File.generated(config, PAGE + "dane.json",
                                content=json.dumps(data, ensure_ascii=False, separators=(",", ":"))))
    return files


if __name__ == "__main__":
    d = build_data()
    print(json.dumps({"exams": len(d["exams"]), "tasks": len(d["tasks"]),
                      "topics": len(d["topics"]), "scenes": len(d["scenes"]),
                      "sections": d["sections"]}, ensure_ascii=False))
