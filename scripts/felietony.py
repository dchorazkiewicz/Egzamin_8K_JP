"""Publish Markdown articles from the repository's felietony directory."""

import re
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode

import yaml
from mkdocs.structure.files import File
from mkdocs.utils import get_relative_url, meta

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "felietony"
INDEX = "felietony/index.md"
REPOSITORY = "https://github.com/dchorazkiewicz/Egzamin_8K_JP"
SOURCE_LINK = re.compile(r"(?<=\]\()((?:\.\./)+(?:analizy|content|lektury)/[^\s)#]+)")
FILTERS = (
    ("lektura", "lektury", "Lektura", "Wszystkie lektury"),
    ("temat", "tematy", "Temat", "Wszystkie tematy"),
)


def repo_source_url(path, target):
    source = (path.parent / target).resolve()
    if not source.is_relative_to(ROOT) or not source.exists():
        return target
    view = "tree" if source.is_dir() else "blob"
    return f"{REPOSITORY}/{view}/main/{quote(source.relative_to(ROOT).as_posix())}"


def article_metadata(path):
    sidecar = path.with_suffix(".yml")
    if not sidecar.is_file():
        return {}
    return yaml.safe_load(sidecar.read_text(encoding="utf-8")) or {}


def tag_links(metadata, catalog_url):
    links = []
    for query, key, label, _ in FILTERS:
        for value in metadata.get(key, []):
            url = escape(f"{catalog_url}?{urlencode({query: value})}")
            links.append(
                f'<a class="e8-felietony-tag" href="{url}" data-{query}="{escape(value)}" '
                f'aria-label="{escape(label)}: {escape(value)}">{escape(value)}</a>'
            )
    return f'<div class="e8-felietony-tags">{"".join(links)}</div>' if links else ""


def catalog(entries, index):
    filters = []
    for query, key, label, placeholder in FILTERS:
        values = sorted({value for _, _, data in entries for value in data.get(key, [])}, key=str.casefold)
        if values:
            options = "".join(f'<option>{escape(value)}</option>' for value in values)
            filters.append(
                f'<label>{label}<select name="{query}" class="e8-select">'
                f'<option value="">{placeholder}</option>{options}</select></label>'
            )
    cards = []
    for title, article, data in entries:
        url = escape(article.url_relative_to(index))
        subtitle = f'<p class="e8-felietony-subtitle">{escape(data["podtytul"])}</p>' if data.get("podtytul") else ""
        summary = f'<p>{escape(data["opis"])}</p>' if data.get("opis") else ""
        cards.append(
            '<li class="e8-felietony-card">'
            f'<h2><a href="{url}">{escape(data.get("tytul") or title)}</a></h2>'
            f'{subtitle}{summary}{tag_links(data, "./")}</li>'
        )
    controls = (
        '<div class="e8-toolbar e8-felietony-filters" hidden>'
        '<label>Szukaj<input name="q" type="search" class="e8-input" '
        'placeholder="Tytuł, lektura lub temat"></label>'
        f'{"".join(filters)}</div>'
    )
    listing = f'<ul class="e8-felietony-list">{"".join(cards)}</ul>' if cards else ""
    return (
        '<section class="e8-felietony">'
        '<header class="e8-catalog-hero e8-felietony-hero"><div>'
        '<h1>Felietony</h1><p>O literaturze, czytaniu i egzaminie ósmoklasisty.</p>'
        '</div></header>'
        f'{controls if cards else ""}{listing}'
        f'<p class="e8-empty e8-felietony-empty" role="status"{" hidden" if cards else ""}>'
        f'{"Brak felietonów dla wybranych filtrów." if cards else "Brak felietonów."}</p>'
        '</section>\n'
    )


def on_files(files, *, config):
    entries = []
    index = File.generated(config, INDEX, content="")

    for path in sorted(SOURCE_DIR.rglob("*.md"), reverse=True):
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
        entries.append((str(title), article, article_metadata(path)))

    index.content_string = catalog(entries, index)
    files.append(index)
    return files


def on_page_content(html, *, page, config, files):
    uri = page.file.src_uri
    if not uri.startswith("felietony/") or uri == INDEX:
        return html

    index = files.get_file_from_path(INDEX)
    catalog_url = get_relative_url(index.url, page.url)
    back = (
        f'<a class="e8-felieton-back" href="{escape(catalog_url)}">'
        '<span aria-hidden="true">←</span> Wszystkie felietony</a>'
    )
    data = article_metadata(ROOT / uri)
    heading, separator, body = html.partition("</h1>")
    if not separator:
        heading, separator, body = f'<h1>{escape(page.title)}</h1>', "", html
    elif data.get("tytul") and data.get("podtytul"):
        # Give the editorial title and subtitle distinct typography in the published view.
        heading = re.sub(r"(<h1\b[^>]*>).*", lambda match: match[1] + escape(data["tytul"]), heading, flags=re.S)
    subtitle = f'<p class="e8-felieton-subtitle">{escape(data["podtytul"])}</p>' if data.get("podtytul") else ""
    return (
        f'<div class="e8-felieton">{back}<header class="e8-catalog-hero e8-felietony-hero">'
        f'<div>{heading}{separator}{subtitle}{tag_links(data, catalog_url)}</div></header>'
        f'<div class="e8-felieton-prose">{body}<footer>{back}</footer></div></div>'
    )
