"""Build into a new directory and swap only after all checks succeed."""
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
from uuid import uuid4
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

from release import feedback, values

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / ".build"
SOURCE = ROOT / "website_src"
OUTPUT = ROOT / "docs"
HOST = "https://substratesolutions.co.uk"
LEGACY = """animations commands controls dependency-injection dependency-property
developer-tools features fonts getting-started icons navigation notify roadmap theme""".split()
PAGES = {
    "": ("Build more. Configure less.", "Developer tools for .NET 10 WPF. Generate ViewModels with Kitten and build native interfaces with Substrate."),
    "kitten": ("Kitten.V for WPF", "Generate observable properties, ViewModels and commands from XAML with a Roslyn incremental generator."),
    "substrate": ("Substrate for WPF", "Explore five MIT-licensed packages for .NET 10, including themed controls, observable state and developer tools."),
    "licensing": ("Licensing", "Compare Substrate MIT terms and the Kitten Free Preview licence for development and distribution."),
    "contact": ("Contact", "Substrate issue reporting, product feedback and licensing enquiries."),
}


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def code(label, language, snippet):
    tokens = highlight(snippet, get_lexer_by_name(language), HtmlFormatter(nowrap=True))
    return Markup(f'<figure><figcaption>{escape(label)}'
                  '<button hidden type="button" aria-live="polite">Copy</button></figcaption>'
                  f'<pre tabindex="0"><code>{tokens.rstrip()}</code></pre></figure>')


def redirect(site, old, target):
    write(site / ("KITTEN.html" if old == "KITTEN" else old + "/index.html"), f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><title>Continue to Substrate Solutions</title>
<link rel="canonical" href="{HOST}{target}">
<meta http-equiv="refresh" content="0;url={target}">
<script>location.replace("{target}" + location.search + location.hash)</script>
</head><body><a href="{target}">Continue to Substrate Solutions</a></body></html>""")


def assemble(site):
    docs = site / "documentation"
    allowed = {"images/SubstrateNew.png", "images/Substrate200.png", "site.css"}
    for source in (ROOT / "docs_src").rglob("*"):
        name = source.relative_to(ROOT / "docs_src").as_posix()
        if source.is_file() and name not in allowed and source.suffix != ".md":
            raise ValueError(f"Review unexpected documentation asset: {name}")
    subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict", "-d", str(docs)],
                   check=True)
    for page in docs.rglob("*.html"):
        write(page, "\n".join(line.rstrip() for line in page.read_text(encoding="utf8").splitlines()).strip())
    env = Environment(loader=FileSystemLoader(SOURCE), autoescape=True, undefined=StrictUndefined)
    for page, (title, description) in PAGES.items():
        name = (Path(page) / "index.html").as_posix()
        html = env.get_template(name).render(
            **values(), feedback=feedback(page), code=code, product=page, title=title, description=description,
            route="/" + name.removesuffix("index.html"),
            github="https://github.com/rharrison891/Substrate.PresentationFramework")
        write(site / name, html)
    for asset in ("site.css", "site.js", "stack.svg", "feedback.css", "feedback.js"):
        write(site / "assets" / asset, (SOURCE / "assets" / asset).read_text(encoding="utf8"))
    for licence in ("kitten.txt", "substrate.txt"):
        shutil.copyfile(SOURCE / "licensing" / licence, site / "licensing" / licence)
    shutil.copyfile(SOURCE / "CNAME", site / "CNAME")
    shutil.copytree(docs / "images", site / "images")
    error = (docs / "404.html").read_text(encoding="utf8")
    alias = """<script>
if (/^\\/KITTEN\\/?$/.test(location.pathname)) location.replace('/kitten/' + location.search + location.hash);
</script>"""
    write(site / "404.html", error.replace("<head>", "<head>" + alias))
    for old in LEGACY:
        redirect(site, old, f"/documentation/{old}/")
    redirect(site, "KITTEN", "/kitten/")
    # MkDocs stamps the build date and gzip time. Index canonical routes only.
    for folder in (docs, site):
        urls = []
        for path in sorted(folder.rglob("index.html")):
            url = "/" + path.relative_to(folder).as_posix().removesuffix("index.html")
            if folder == site and url.strip("/") in [*LEGACY, "KITTEN"]:
                continue
            prefix = "/documentation" if folder == docs else ""
            urls.append(f"<url><loc>{HOST}{prefix}{url}</loc></url>")
        xml = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(urls) + "</urlset>"
        write(folder / "sitemap.xml", xml)
        (folder / "sitemap.xml.gz").write_bytes(gzip.compress(xml.encode(), mtime=0))


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids.add(value)
            if key in ("href", "src", "poster") and value:
                self.links.append(value)


def validate(site):
    if (site / "CNAME").read_text().strip() != urlsplit(HOST).hostname:
        raise ValueError("CNAME mismatch")
    files = {"/" + p.relative_to(site).as_posix(): p for p in site.rglob("*") if p.is_file()}
    pages, links = {}, []
    index = "/documentation/search/search_index.json"
    entries = json.loads(files[index].read_text(encoding="utf8"))["docs"]
    if not any(entry["location"] == "kitten/" for entry in entries):
        raise ValueError("Quick start missing from search")
    links.extend(("/documentation/", entry["location"]) for entry in entries)
    for url, path in files.items():
        if path.suffix not in {".html", ".css", ".js", ".json", ".svg", ".xml", ".txt", ".map", ".png", ".gz", ""}:
            raise ValueError(f"Unexpected output: {url}")
        if path.suffix in {".gz", ".png"}:
            continue
        data = path.read_text(encoding="utf8")
        if re.search(r"(?i)[a-z]:[\\/]+users[\\/]|file:///|github\.com/[^/\s]+/kitten|Release-20261216", data):
            raise ValueError(f"Private reference in {url}")
        if path.suffix == ".html":
            parser = pages[url] = Links()
            parser.feed(data)
            config = re.search(r'<script id="__config"[^>]*>(.*?)</script>', data)
            if config:
                parser.links.append(json.loads(config.group(1))["search"])
            links.extend((url, dst) for dst in parser.links)
            if "<title>" not in data or "{{ " in data:
                raise ValueError(f"Incomplete rendering: {url}")
        if path.suffix == ".css":
            links.extend((url, dst) for dst in re.findall(r"""url\(['"]?([^'")]+)""", data))
    for route in [*PAGES, *LEGACY, "documentation", "documentation/kitten"]:
        links.append(("/", f"/{route}/" if route else "/"))
    links.extend(("/", link) for link in ["/documentation/search/search_index.json", "/404.html", "/KITTEN.html"])
    errors = []
    for src, dst in links:
        target = urlsplit(urljoin(HOST + src, dst))
        if target.hostname != urlsplit(HOST).hostname:
            continue
        key = unquote(target.path)
        if key.endswith("/"):
            key += "index.html"
        if key not in files or (target.fragment and key in pages and unquote(target.fragment) not in pages[key].ids):
            errors.append(f"{src} -> {dst}")
    if errors:
        raise ValueError("Broken links:\n" + "\n".join(errors[:20]))
    print(f"Validated {len(files)} files, {len(pages)} HTML pages and {len(links)} references.")


def main():
    os.chdir(ROOT)
    BUILD.mkdir(exist_ok=True)
    # A Windows TemporaryDirectory can impose owner-only ACLs that survive a
    # rename. Create the staging root with normal repository inheritance.
    site = BUILD / f"site-{uuid4().hex}"
    site.mkdir()
    try:
        assemble(site)
        validate(site)
        backup = None
        if OUTPUT.exists():
            backup = BUILD / "previous"
            try:
                if backup.exists():
                    shutil.rmtree(backup)
            except PermissionError:
                backup = BUILD / f"previous-{uuid4().hex}"
                print(f"Cannot clear .build/previous. Saving current site in .build/{backup.name}.",
                      file=sys.stderr)
            OUTPUT.rename(backup)
        try:
            site.rename(OUTPUT)
        except OSError:
            if backup is not None:
                backup.rename(OUTPUT)
            raise
    finally:
        if site.exists():
            shutil.rmtree(site)
    print("Assembled docs/")


if __name__ == "__main__":
    main()
