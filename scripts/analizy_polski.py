"""Independent literature dashboard. Read CKE modules, not editorial summaries."""
from pathlib import Path, PurePosixPath
import json
import re
from collections import defaultdict
from html import unescape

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


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def boundary(pattern):
    return r"(?<!\w)(?:" + pattern + r")(?!\w)"


def scan_text(path):
    raw = path.read_text(encoding="utf-8")
    soup = BeautifulSoup(markdown(raw, extensions=["tables", "md_in_html"]), "html.parser")
    for tag in soup(["script", "style"]):
        tag.decompose()
    marked = [x.get_text(" ", strip=True) for x in soup.select("em,i,cite")]
    for image in soup.find_all("img"):
        image.replace_with(" " + image.get("alt", "") + " ")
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


def node_sections(owner):
    """Include child questions, but count their parent task only once."""
    for meta in sorted([owner / "zadanie.yml", *owner.glob("**/zadanie.yml"),
                        *owner.glob("**/temat.yml")]):
        if not meta.is_file():
            continue
        data = load(meta)
        for entry in data.get("sekcje", []):
            path = entry.get("plik")
            kind = entry.get("typ")
            document = entry.get("dokument")
            if not path or entry.get("status") not in {"zweryfikowano", "przepisano"}:
                continue
            if (document == "arkusz" and kind == "polecenie"):
                role = "polecenie"
            elif document == "klucz" and kind in {"rozwiazania", "przyklady", "rozwiazanie", "odpowiedz", "przyklad"}:
                role = "klucz"
            else:
                continue
            yield role, meta.parent / path


def build_data():
    works = compile_dictionary()
    work_ids = {w["id"] for w in works}
    exams, tasks = [], []
    section_count = 0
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
                      "main": main, "tasks": len(d["zadania"])})
        ctx = None
        for n in d["zadania"]:
            num = int(n)
            if num in starts:
                ctx = starts[num]
            owner = folder / "zadania" / str(n).zfill(2)
            # Metadata number is the actual anchor (no padded 01).
            meta = load(owner / "zadanie.yml")
            title_hits = {"polecenie": set(), "klucz": set()}
            parts = {"polecenie": [], "klucz": []}
            seen = set()
            for role, path in node_sections(owner):
                if (role, path) in seen:
                    continue
                seen.add((role, path))
                section_count += 1
                plain, marked = scan_text(path)
                parts[role].append((plain, marked))
                title_hits[role].update(find_titles(plain, marked, works))
            # Use explicit names from both roles, and the preceding main text,
            # only as context for ambiguous character names. Title counts remain explicit.
            context = title_hits["polecenie"] | title_hits["klucz"] | ({ctx} if ctx else set())
            # Unique character names can establish the work context (e.g. Cześnik).
            all_parts = parts["polecenie"] + parts["klucz"]
            unique = find_characters(all_parts, works, context)
            context |= {x.split("::", 1)[0] for x in unique}
            people = {role: sorted(find_characters(parts[role], works, context))
                      for role in parts}
            tasks.append({"id": meta["id"], "exam": exam_id, "n": num,
                          "url": base_url + "#zadanie-" + str(meta["numer"]),
                          "titles": {role: sorted(v) for role, v in title_hits.items()},
                          "people": people})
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
    return {"years": sorted({e["year"] for e in exams}), "exams": exams,
            "tasks": tasks, "sections": section_count,
            "works": [{"id": w["id"], "title": w["tytul"],
                       "people": [{"id": w["id"] + "::" + p["name"], "name": p["name"]}
                                  for p in w["postacie"]]} for w in works],
            "groups": [{"id": g["id"], "name": g["nazwa"], "axis": g["os"]} for g in groups],
            "topics": topics, "scenes": scenes}


def on_files(files, *, config):
    data = build_data()
    files.append(File.generated(config, PAGE + "dane.json",
                                content=json.dumps(data, ensure_ascii=False, separators=(",", ":"))))
    return files


if __name__ == "__main__":
    d = build_data()
    print(json.dumps({"exams": len(d["exams"]), "tasks": len(d["tasks"]),
                      "topics": len(d["topics"]), "scenes": len(d["scenes"]),
                      "sections": d["sections"]}, ensure_ascii=False))
