"""Publish Markdown articles from the repository's felietony directory."""

import re
from html import escape
from pathlib import Path
from urllib.parse import quote

from mkdocs.structure.files import File
from mkdocs.utils import meta

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "felietony"
INDEX = "felietony/index.md"
REPOSITORY = "https://github.com/dchorazkiewicz/Egzamin_8K_JP"
SOURCE_LINK = re.compile(r"(?<=\]\()((?:\.\./)+(?:analizy|content)/[^\s)#]+)")


def repo_source_url(path, target):
    source = (path.parent / target).resolve()
    if not source.is_relative_to(ROOT) or not source.exists():
        return target
    view = "tree" if source.is_dir() else "blob"
    return f"{REPOSITORY}/{view}/main/{quote(source.relative_to(ROOT).as_posix())}"


def on_files(files, *, config):
    entries = []
    index = File.generated(config, INDEX, content="")

    for path in sorted(SOURCE_DIR.rglob("*.md")):
        if path.name.lower() in {"index.md", "readme.md"}:
            continue
        markdown = path.read_text(encoding="utf-8-sig")
        body, metadata = meta.get_data(markdown)
        heading = re.match(r"\s*#\s+(.+?)\s*#*\s*(?:\n|$)", body)
        title = metadata.get("title") or (heading[1] if heading else path.stem.replace("-", " "))

        uri = "felietony/" + path.relative_to(SOURCE_DIR).as_posix()
        published = SOURCE_LINK.sub(lambda match: repo_source_url(path, match[0]), markdown)
        article = File.generated(config, uri, content=published)
        files.append(article)
        entries.append((str(title), article))

    for section in config.nav:
        if isinstance(section, dict) and "Felietony" in section:
            section["Felietony"] = [{"Wszystkie felietony": INDEX}] + [
                {title: article.src_uri} for title, article in entries
            ]
            break

    links = "\n".join(
        f'<li><a href="{escape(article.url_relative_to(index))}">{escape(title)}</a></li>'
        for title, article in entries
    )
    index.content_string = (
        "# Felietony\n\n"
        "O literaturze, czytaniu i egzaminie ósmoklasisty.\n\n"
        + (f'<ul class="e8-felietony-list">\n{links}\n</ul>' if entries else "Brak felietonów.")
        + "\n"
    )
    files.append(index)
    return files


def on_page_content(html, *, page, config, files):
    if page.file.src_uri.startswith("felietony/") and page.file.src_uri != INDEX:
        return f'<div class="e8-felieton">{html}</div>'
    return html
