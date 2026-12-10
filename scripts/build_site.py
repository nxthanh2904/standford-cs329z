"""Build static lessons from content/*.md. Run from any working directory."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote, quote
import argparse
import hashlib
import json
import os
import re
import sys

try:
    import markdown
except ImportError:
    raise SystemExit("Install build dependencies: python -m pip install -r scripts/requirements.txt")

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
TEMPLATE = ROOT / "scripts/templates/lecture.html"


def rebase_links(text, source, output):
    """Author paths resolve relative to the Markdown file, including raw HTML."""
    def rewrite(match):
        value = match.group(3)
        url = urlsplit(value)
        if url.scheme or url.netloc or not url.path or value.startswith("/"):
            return match.group(0)
        target = (source.parent / unquote(url.path)).resolve()
        if not target.is_relative_to(ROOT):
            raise ValueError(f"Link outside repository: {value}")
        if not target.exists():
            raise ValueError(f"Missing linked file: {source.name}: {value}")
        path = quote(Path(os.path.relpath(target, output.parent)).as_posix(), safe="/.-_")
        suffix = ("?" + url.query if url.query else "") + ("#" + url.fragment if url.fragment else "")
        return match.group(1) + match.group(2) + path + suffix + match.group(2)
    return re.sub(r'''((?:href|src)=)(["'])(.*?)(?:\2)''', rewrite, text)


class PageCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.stack = [], [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            raise ValueError(f"Unbalanced HTML tag: {tag}")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.handle_endtag(tag)


def check_site():
    pages = {}
    for path in SITE.rglob("*.html"):
        parser = PageCheck()
        parser.feed(path.read_text(encoding="utf-8"))
        if parser.stack or len(parser.ids) != len(set(parser.ids)):
            raise ValueError(f"Unbalanced tags or duplicate IDs: {path}")
        pages[path.resolve()] = parser
    for path, parser in pages.items():
        for value in parser.links:
            url = urlsplit(value)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.is_relative_to(ROOT) or not target.exists():
                raise ValueError(f"Broken local reference: {path}: {value}")
            if url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                raise ValueError(f"Broken anchor: {path}: {value}")
    print(f"PASS: {len(pages)} HTML pages; tags, IDs, local links, anchors and assets")
    integrity_files = []
    raw_manifest = ROOT / "notes/raw-source-manifest.json"
    if raw_manifest.exists():
        integrity_files.extend(json.loads(raw_manifest.read_text(encoding="utf-8"))["files"])
    for manifest in (ROOT / "notes").glob("lecture-*/slide-crops.json"):
        integrity_files.extend(json.loads(manifest.read_text(encoding="utf-8"))["crops"])
    for entry in integrity_files:
        file = (ROOT / entry["path"]).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file():
            raise ValueError(f"Missing integrity file: {file}")
        actual = hashlib.sha256(file.read_bytes()).hexdigest()
        if actual != entry["sha256"]:
            raise ValueError(f"Integrity mismatch: {file}")
    print(f"PASS: SHA-256 for {len(integrity_files)} raw/image files")


def build():
    template = TEMPLATE.read_text(encoding="utf-8")
    catalog = []
    for source in sorted((ROOT / "content").glob("lecture-*.md")):
        output = SITE / "lectures" / (source.stem + ".html")
        output.parent.mkdir(parents=True, exist_ok=True)
        article = markdown.markdown(source.read_text(encoding="utf-8"), extensions=["extra", "md_in_html", "sane_lists"])
        article = rebase_links(article, source, output)
        title_match = re.search(r"<h1[^>]*>(.*?)</h1>", article, re.S)
        if not title_match:
            raise ValueError(f"Missing H1 in {source}")
        title = " ".join(re.sub(r"<[^>]+>", " ", title_match[1]).split())
        nav = []
        for section, heading in re.findall(r'<section\b[^>]*\bid="([^"]+)"[^>]*>.*?<h2[^>]*>(.*?)</h2>', article, re.S):
            label = re.sub(r"<[^>]+>", "", heading)
            nav.append(f'<a href="#{escape(section, quote=True)}">{label}</a>')
        substitutions = {"TITLE": escape(title), "DESCRIPTION": escape("Tài liệu tự học tiếng Việt CS329Z: " + title), "ARTICLE": article, "NAV": "\n".join(nav),
                         "PDF": f"../../docs/{source.stem}/slides.pdf", "TRANSCRIPT": f"../../docs/{source.stem}/transcript.txt"}
        page = template
        for key, value in substitutions.items():
            page = page.replace("@@" + key + "@@", value)
        if re.search(r"@@[A-Z]+@@", page):
            raise ValueError("Unresolved template field")
        output.write_text(page, encoding="utf-8")
        catalog.append((source.stem, title))
    cards = "\n".join(f'<li><a href="lectures/{key}.html">{escape(key.replace("lecture-", "Bài "))} · {escape(title)}</a><p class="subtle">Đã có giáo trình, hình trích từ slide, bài tập và nguồn đối chiếu.</p></li>' for key, title in catalog)
    completed = {key for key, _ in catalog}
    pending = "\n".join(f'<li><strong>{escape(folder.name.replace("lecture-", "Bài "))}</strong> · Đã có tài liệu raw, chưa biên soạn. <a href="../docs/{folder.name}/slides.pdf">Slide</a> · <a href="../docs/{folder.name}/transcript.txt">Transcript</a></li>' for folder in sorted((ROOT / "docs").glob("lecture-*")) if folder.name not in completed)
    home = f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CS329Z · Tài liệu tự học tiếng Việt</title><link rel="stylesheet" href="assets/css/course.css"></head>
<body><main><article class="reading"><header><p class="eyebrow">Stanford CS329Z · Engineering AI Agents</p><h1>Từ mô hình đến hệ thống Agent</h1><p class="lead">Tài liệu tự học bằng tiếng Việt, giữ thuật ngữ chuyên ngành bằng tiếng Anh. Mỗi bài kết hợp slide, transcript, giải thích, ví dụ và nghiên cứu có dẫn nguồn.</p><p class="subtle">Biên soạn độc lập; không phải giáo trình hay bản dịch chính thức của Stanford.</p></header><section aria-labelledby="available"><h2 id="available">Bài học đã biên soạn</h2><ul class="source-list">{cards}</ul></section><section aria-labelledby="pending"><h2 id="pending">Tài liệu chờ biên soạn</h2><ul>{pending}</ul></section><footer>Nội dung cốt lõi đọc được offline khi giữ nguyên cấu trúc repo. Liên kết nghiên cứu bên ngoài cần mạng. <a href="../README.md">Hướng dẫn dự án</a></footer></article></main></body></html>'''
    (SITE / "index.html").write_text(home, encoding="utf-8")
    print(f"Built {len(catalog)} lessons and course index")
    check_site()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check existing HTML without rebuilding")
    args = parser.parse_args()
    try:
        check_site() if args.check else build()
    except (ValueError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
