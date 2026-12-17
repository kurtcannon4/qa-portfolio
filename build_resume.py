"""Build the public resume PDF from portfolio/resume.html using the standard library."""

from html.parser import HTMLParser
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "portfolio" / "resume.html"
OUTPUT = ROOT / "portfolio" / "Kurt_Cannon_Resume.pdf"


class Node:
    def __init__(self, tag="", attrs=()):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []

    def find(self, tag=None, cls=None):
        found = []
        for child in self.children:
            if isinstance(child, Node):
                if (not tag or child.tag == tag) and (
                    not cls or cls in child.attrs.get("class", "").split()
                ):
                    found.append(child)
                found.extend(child.find(tag, cls))
        return found

    def text(self):
        return " ".join(
            " ".join(c.text() if isinstance(c, Node) else c for c in self.children).split()
        )


class Tree(HTMLParser):
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
            "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.root = Node()
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in self.VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def plain(text):
    text = text.translate(str.maketrans({
        "–": "-", "—": "-", "’": "'", "‘": "'", "“": '"', "”": '"',
        "·": "|", "•": "-", "↗": "",
    }))
    return unicodedata.normalize("NFKD", text).encode("ascii", "replace").decode()


# Helvetica widths in thousandths of an em, for the printable ASCII range.
WIDTHS = [
    278,278,355,556,556,889,667,191,333,333,389,584,278,333,278,278,
    556,556,556,556,556,556,556,556,556,556,278,278,584,584,584,556,1015,
    667,667,722,722,667,611,778,722,278,500,667,556,833,722,778,667,778,722,
    667,611,722,667,944,667,667,611,278,278,278,469,556,333,
    556,556,500,556,556,278,556,556,222,222,500,222,833,556,556,556,556,333,
    500,278,556,500,722,500,500,500,334,260,334,584,
]


def width(text, size, bold=False):
    units = sum(WIDTHS[ord(c) - 32] if 32 <= ord(c) <= 126 else 556 for c in text)
    return units * size / 1000 * (1.07 if bold else 1)


def wrap(text, size, max_width, bold=False):
    lines = []
    line = ""
    for word in plain(text).split():
        candidate = (line + " " + word).strip()
        if line and width(candidate, size, bold) > max_width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def literal(text):
    return "(" + plain(text).replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)") + ")"


class ResumePDF:
    LEFT, RIGHT, BOTTOM = 48, 564, 55

    def __init__(self):
        self.pages = []
        self.new_page(first=True)

    def new_page(self, first=False):
        self.pages.append({"ops": ["1 1 1 rg 0 0 612 792 re f"], "links": []})
        self.page = self.pages[-1]
        self.y = 744
        if not first:
            self.draw("Kurt Cannon | Resume", self.LEFT, self.y, 11, True)
            self.y -= 15
            self.rule()
            self.y -= 20

    def ensure(self, height):
        if self.y - height < self.BOTTOM:
            self.new_page()

    def draw(self, text, x, y, size=10.5, bold=False, color="0.12 0.22 0.25", link=None):
        text = plain(text)
        font = "F2" if bold else "F1"
        self.page["ops"].append(
            f"BT /{font} {size} Tf {color} rg 1 0 0 1 {x:.2f} {y:.2f} Tm {literal(text)} Tj ET"
        )
        if link:
            self.page["links"].append((x, y - 2, x + width(text, size, bold), y + size, link))

    def rule(self):
        self.page["ops"].append(
            f"0.72 0.81 0.81 RG 0.7 w {self.LEFT} {self.y:.2f} m {self.RIGHT} {self.y:.2f} l S"
        )

    def paragraph(self, text, size=10.5, leading=15, indent=0, bold=False, color="0.12 0.22 0.25"):
        for line in wrap(text, size, self.RIGHT - self.LEFT - indent, bold):
            self.ensure(leading)
            self.draw(line, self.LEFT + indent, self.y, size, bold, color)
            self.y -= leading

    def heading(self, text):
        self.ensure(65)
        self.y -= 9
        self.draw(text, self.LEFT, self.y, 15, True, "0.00 0.43 0.43")
        self.y -= 8
        self.rule()
        self.y -= 20

    def save(self, path):
        objects = []

        def add(data=b""):
            objects.append(data.encode("ascii") if isinstance(data, str) else data)
            return len(objects)

        def put(index, data):
            objects[index - 1] = data.encode("ascii") if isinstance(data, str) else data

        regular = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
        bold = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
        catalog, tree = add(), add()
        page_ids = []
        for number, page in enumerate(self.pages, 1):
            self.page = page
            self.draw(f"Kurt Cannon | {number} / {len(self.pages)}", self.LEFT, 30, 9,
                      color="0.32 0.40 0.42")
            stream = ("\n".join(page["ops"]) + "\n").encode("ascii")
            content = add(b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"endstream")
            annotations = []
            for x1, y1, x2, y2, uri in page["links"]:
                annotations.append(add(
                    f"<< /Type /Annot /Subtype /Link /Rect [{x1:.2f} {y1:.2f} {x2:.2f} {y2:.2f}] "
                    f"/Border [0 0 0] /A << /S /URI /URI {literal(uri)} >> >>"
                ))
            annots = " ".join(f"{i} 0 R" for i in annotations)
            page_ids.append(add(
                f"<< /Type /Page /Parent {tree} 0 R /MediaBox [0 0 612 792] "
                f"/Resources << /Font << /F1 {regular} 0 R /F2 {bold} 0 R >> >> "
                f"/Contents {content} 0 R /Annots [{annots}] >>"
            ))
        put(catalog, f"<< /Type /Catalog /Pages {tree} 0 R >>")
        put(tree, f"<< /Type /Pages /Count {len(page_ids)} /Kids [{' '.join(f'{i} 0 R' for i in page_ids)}] >>")
        data = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = [0]
        for i, obj in enumerate(objects, 1):
            offsets.append(len(data))
            data.extend(f"{i} 0 obj\n".encode() + obj + b"\nendobj\n")
        xref = len(data)
        data.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
        for offset in offsets[1:]:
            data.extend(f"{offset:010d} 00000 n \n".encode())
        data.extend(f"trailer\n<< /Size {len(offsets)} /Root {catalog} 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
        path.write_bytes(data)


def build():
    parser = Tree()
    parser.feed(SOURCE.read_text(encoding="utf-8"))
    main = parser.root.find("main")[0]
    pdf = ResumePDF()
    pdf.draw(main.find("h1")[0].text(), pdf.LEFT, pdf.y, 29, True)
    pdf.y -= 23
    pdf.draw(main.find(cls="resume-role")[0].text(), pdf.LEFT, pdf.y, 13, True, "0.00 0.43 0.43")
    pdf.y -= 20
    links = [
        ("kurt@kurtcannon.com", "mailto:kurt@kurtcannon.com"),
        ("kurtcannon.com", "https://kurtcannon.com/"),
        ("LinkedIn", "https://www.linkedin.com/in/cannonkurt/"),
    ]
    x = pdf.LEFT
    for label, uri in links:
        pdf.draw(label, x, pdf.y, 10, color="0.00 0.43 0.43", link=uri)
        x += width(label, 10) + 18
    pdf.y -= 19
    pdf.rule()
    pdf.y -= 20
    pdf.paragraph(main.find(cls="resume-summary")[0].text())
    for section in main.find("section", "resume-section"):
        pdf.heading(section.find("h2")[0].text())
        for index, item in enumerate(section.find("article", "resume-item")):
            # Keep the earlier support role with the skills and education on page two.
            if index == 3:
                pdf.new_page()
                pdf.heading("Experience continued")
            pdf.ensure(75)
            pdf.paragraph(item.find("h3")[0].text(), 12, 16, bold=True)
            org = item.find(cls="resume-org")[0].text()
            dates = item.find(cls="resume-dates")[0].text()
            pdf.paragraph(f"{org} | {dates}", 9.5, 14, color="0.32 0.40 0.42")
            pdf.y -= 3
            for bullet in item.find("li"):
                pdf.paragraph("- " + bullet.text(), 11, 16, indent=8)
                pdf.y -= 2
            pdf.y -= 9
        for grid in section.find(cls="resume-skill-grid"):
            for cell in grid.find("div"):
                pdf.ensure(50)
                pdf.paragraph(cell.find("h3")[0].text(), 11, 15, bold=True)
                pdf.paragraph(cell.find("p")[0].text(), 10.5, 14)
                pdf.y -= 6
        if "resume-education" in section.attrs.get("class", ""):
            for paragraph in section.find("p"):
                pdf.paragraph(paragraph.text())
    pdf.save(OUTPUT)
    print(f"Built {OUTPUT.name} with {len(pdf.pages)} pages")


if __name__ == "__main__":
    build()
