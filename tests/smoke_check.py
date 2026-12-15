from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted(ROOT.rglob("*.html"))


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.images = []
        self.lang = None
        self.title = False
        self.h1 = False
        self.main = False
        self.description = False
        self.title_depth = 0
        self.h1_depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append((attrs["href"], attrs.get("rel", "")))
        if tag == "img":
            self.images.append(attrs.get("alt"))
        if tag == "main":
            self.main = True
        if tag == "meta" and attrs.get("name", "").lower() == "description" and attrs.get("content"):
            self.description = True
        if tag == "title":
            self.title_depth += 1
        if tag == "h1":
            self.h1_depth += 1

    def handle_endtag(self, tag):
        if tag == "title" and self.title_depth:
            self.title = True
            self.title_depth -= 1
        if tag == "h1" and self.h1_depth:
            self.h1 = True
            self.h1_depth -= 1


errors = []
if not PAGES:
    errors.append("No HTML pages found")

for page in PAGES:
    parser = PageParser()
    source = page.read_text(encoding="utf-8")
    parser.feed(source)
    relpath = page.relative_to(ROOT)
    for label, condition in (("lang attribute", parser.lang), ("title", parser.title), ("h1", parser.h1), ("main landmark", parser.main), ("meta description", parser.description)):
        if not condition:
            errors.append(f"{relpath}: missing {label}")
    for alt in parser.images:
        if alt is None:
            errors.append(f"{relpath}: image is missing alt text")
    for href, rel in parser.links:
        if href.startswith("https://"):
            if "noreferrer" not in rel.split():
                errors.append(f"{relpath}: external link missing rel=noreferrer: {href}")
        elif href.startswith("#"):
            if href[1:] not in parser.ids:
                errors.append(f"{relpath}: missing anchor target {href}")
        elif not href.startswith(("mailto:", "tel:", "javascript:")):
            target = (page.parent / href.split("#", 1)[0]).resolve()
            if not target.exists():
                errors.append(f"{relpath}: missing local target {href}")
    if "styles.css" not in source and page.name == "index.html":
        errors.append("index.html: stylesheet reference missing")
    if "@import url('https://fonts.googleapis.com" in (ROOT / "styles.css").read_text(encoding="utf-8"):
        errors.append("styles.css: unexpected remote font dependency")
    if "kurtc14@gmail.com" in source or "801-850-1476" in source:
        errors.append(f"{relpath}: personal contact detail appears in portfolio HTML")
    if "—" in source:
        errors.append(f"{relpath}: em dash found")

if errors:
    print("FAIL")
    print("\n".join(f"- {error}" for error in errors))
    sys.exit(1)

print(f"PASS: {len(PAGES)} HTML pages passed structural, link, and privacy smoke checks.")
