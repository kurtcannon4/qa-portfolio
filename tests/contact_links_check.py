"""Check the published contact destinations and downloadable resume locally."""

from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ADDRESSES = {f"{name}@kurtcannon.com" for name in
             ("kurt", "contact", "qa", "techhelp", "support")}
REQUIRED = {
    "index.html": {"contact"},
    "portfolio/index.html": {"kurt", "contact"},
    "portfolio/resume.html": {"kurt", "contact"},
    "services/index.html": {"qa", "contact"},
    "book/index.html": {"qa", "contact"},
    "contact/index.html": {"kurt", "contact", "qa", "techhelp", "support"},
    "portfolio/projects/penguzzle.html": {"support", "contact"},
    "portfolio/projects/hushdraw.html": {"support", "contact"},
}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.current = [dict(attrs).get("href", ""), ""]

    def handle_data(self, data):
        if self.current is not None:
            self.current[1] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.current is not None:
            self.links.append(self.current)
            self.current = None


errors = []
for page in sorted(ROOT.rglob("*.html")):
    relative = page.relative_to(ROOT).as_posix()
    source = page.read_text(encoding="utf-8")
    parser = Links()
    parser.feed(source)
    seen = set()
    for href, label in parser.links:
        if href.lower().startswith("mailto:"):
            url = urlsplit(href)
            address = unquote(url.path)
            if address not in ADDRESSES or url.query or url.fragment or not href.startswith("mailto:"):
                errors.append(f"{relative}: invalid email link {href}")
            seen.add(address)
            if "@" in label and label.strip() != address:
                errors.append(f"{relative}: email label does not match {href}")
    for address in re.findall(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", source, re.I):
        if address not in ADDRESSES:
            errors.append(f"{relative}: unexpected email address {address}")
    for name in REQUIRED.get(relative, set()):
        if f"{name}@kurtcannon.com" not in seen:
            errors.append(f"{relative}: missing {name} email link")

pdf = (ROOT / "portfolio" / "Kurt_Cannon_Resume.pdf").read_bytes()
if not pdf.startswith(b"%PDF-") or b"%%EOF" not in pdf:
    errors.append("Resume is not a complete PDF")
uris = re.findall(rb"/URI \(([^)]*)\)", pdf)
email_uris = [uri.decode("ascii") for uri in uris if uri.startswith(b"mailto:")]
if email_uris != ["mailto:kurt@kurtcannon.com"]:
    errors.append(f"Unexpected PDF email links: {email_uris}")
if b"kurt@kurtcannon.com" not in pdf:
    errors.append("Primary email missing from PDF text")

if errors:
    raise SystemExit("\n".join(errors))
print("PASS: All page email destinations and PDF email link match the approved addresses.")
