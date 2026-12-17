"""Check local page links, assets, fragments, redirects and the sitemap."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag in ("a", "link") and attrs.get("href"):
            self.targets.append(attrs["href"])
        if tag == "script" and attrs.get("src"):
            self.targets.append(attrs["src"])
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            match = re.search(r"url=(.+)", attrs.get("content", ""), re.I)
            if match:
                self.targets.append(match.group(1))

pages = {}
for path in ROOT.rglob("*.html"):
    parser = Page()
    parser.feed(path.read_text(encoding="utf-8"))
    pages[path.resolve()] = parser

errors = []
for path, page in pages.items():
    for target in page.targets:
        url = urlsplit(target)
        if url.scheme or url.netloc:
            continue
        dest = (path.parent / unquote(url.path)).resolve() if url.path else path
        if dest.is_dir():
            dest = dest / "index.html"
        if not dest.is_relative_to(ROOT) or not dest.is_file():
            errors.append(f"{path.relative_to(ROOT)}: missing {target}")
        elif url.fragment and dest in pages and unquote(url.fragment) not in pages[dest].ids:
            errors.append(f"{path.relative_to(ROOT)}: missing fragment {target}")

ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
for loc in ET.parse(ROOT / "sitemap.xml").findall("s:url/s:loc", ns):
    url = urlsplit(loc.text)
    dest = ROOT / url.path.lstrip("/")
    if dest.is_dir():
        dest = dest / "index.html"
    if url.scheme != "https" or url.netloc != "kurtcannon.com" or not dest.is_file():
        errors.append(f"Invalid sitemap URL: {loc.text}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"PASS: {len(pages)} pages have valid local links, assets and fragments; sitemap routes exist.")
