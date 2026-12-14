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
from datetime import date

try:
    import markdown
except ImportError:
    raise SystemExit("Install build dependencies: python -m pip install -r scripts/requirements.txt")

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
TEMPLATE = ROOT / "scripts/templates/lecture.html"
KNOWLEDGE = {"glossary": "Glossary", "concept-map": "Concept map", "references": "Nguồn tham khảo"}


def published_target(source):
    if source.parent == ROOT / "knowledge" and source.stem in KNOWLEDGE and source.suffix == ".md":
        return SITE / "knowledge" / (source.stem + ".html")
    if source.parent == ROOT / "content" and source.suffix == ".md" and source.stem.startswith("lecture-"):
        return SITE / "lectures" / (source.stem + ".html")
    return source


def render_concept_maps(text):
    """Render the source's simple directed graphs as offline HTML relations."""
    def render(match):
        labels, groups = {}, {}
        lines = match[1].strip().splitlines()
        if lines.pop(0).strip() != "flowchart TD":
            raise ValueError("Unsupported concept map direction")
        for line in lines:
            edge = re.fullmatch(r"\s*(\w+)(?:\[([^\]]+)\])?\s*-->\s*(\w+)(?:\[([^\]]+)\])?\s*", line)
            if not edge:
                raise ValueError(f"Unsupported concept map relation: {line}")
            start, start_label, end, end_label = edge.groups()
            if start_label:
                labels[start] = start_label
            if end_label:
                labels[end] = end_label
            groups.setdefault(start, []).append(end)
        rows = []
        for start, targets in groups.items():
            nodes = "".join(f'<li>{escape(labels.get(target, target))}</li>' for target in targets)
            rows.append(f'<div class="concept-relation"><dt>{escape(labels.get(start, start))}</dt>'
                        f'<dd><span class="concept-arrow" aria-hidden="true">→</span><ul>{nodes}</ul></dd></div>')
        return ('<figure class="concept-map"><figcaption>Đọc theo chiều mũi tên: '
                'khái niệm gốc → các khái niệm được nối tới trong bản đồ.</figcaption><dl>'
                + "".join(rows) + '</dl></figure>')
    return re.sub(r"```mermaid\s*\n(.*?)```", render, text, flags=re.S)


def build_knowledge():
    template = (ROOT / "scripts/templates/knowledge.html").read_text(encoding="utf-8")
    for key, label in KNOWLEDGE.items():
        source = ROOT / "knowledge" / (key + ".md")
        output = published_target(source)
        output.parent.mkdir(parents=True, exist_ok=True)
        renderer = markdown.Markdown(extensions=["extra", "sane_lists", "toc"])
        article = renderer.convert(render_concept_maps(source.read_text(encoding="utf-8")))
        article = rebase_links(article, source, output)
        article = re.sub(r"(<table>.*?</table>)", r'<div class="table-wrap" tabindex="0" role="region" aria-label="Bảng tra cứu, cuộn ngang để xem đầy đủ">\1</div>', article, flags=re.S)
        links = "\n".join(f'<a href="{name}.html"' + (' aria-current="page"' if name == key else '')
                          + f'>{escape(title)}</a>' for name, title in KNOWLEDGE.items())
        page = template
        for field, value in {"TITLE": escape(label), "ARTICLE": article, "NAV": links, "TOC": renderer.toc}.items():
            page = page.replace("@@" + field + "@@", value)
        if re.search(r"@@[A-Z_]+@@", page):
            raise ValueError("Unresolved knowledge template field")
        output.write_text(page, encoding="utf-8")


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
        target = published_target(target)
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


def course_catalog(catalog):
    """Combine the saved official schedule with the lessons actually built locally."""
    outline = json.loads((ROOT / "knowledge/course-outline.json").read_text(encoding="utf-8"))
    completed = {key for key, _ in catalog}
    sessions = outline["sessions"]
    ids = [item["lecture_id"] for item in sessions if item["lecture_id"]]
    if len(ids) != len(set(ids)) or not completed.issubset(ids):
        raise ValueError("Course outline has duplicate IDs or misses a published lesson")
    groups = {}
    weekdays = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]
    def source_link(url, label):
        return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'
    for item in sessions:
        day = date.fromisoformat(item["date"])
        label = f'{weekdays[day.weekday()]}, {day:%d/%m}'
        time = f'<time datetime="{day.isoformat()}">{label}</time>'
        key = item["lecture_id"]
        if not key:
            event_title = "Nghỉ Thanksgiving" if item["kind"] == "break" else "Final Project Demo Day"
            row = (f'<li class="schedule-event"><div>{time}<strong>{event_title}</strong></div>'
                   + (f'<p>{escape(item["summary_vi"])}</p>' if item["kind"] == "demo" else '') + '</li>')
        else:
            ready = key in completed
            number = key.removeprefix("lecture-")
            kind = {"lecture": "Bài giảng", "guest": "Buổi khách mời", "chat": "Trò chuyện"}[item["kind"]]
            title = escape(item["title"])
            title = (f'<a class="lesson-title lesson-open" href="lectures/{key}.html">{title}</a>' if ready
                     else f'<strong class="lesson-title">{title}</strong>')
            links = " ".join(source_link(item[field], label) for field, label in (
                ("slides_url", "Slide gốc"), ("video_url", "Video gốc"), ("code_url", "Code bài giảng")) if item.get(field))
            readings = ""
            count = len(item.get("readings", [])) + len(item.get("additional", []))
            if count:
                parts = []
                for field, heading in (("readings", "Readings chính"), ("additional", "Đọc thêm")):
                    if item.get(field):
                        sources = "".join('<li>' + source_link(ref["url"], ref["text"]) + '</li>' for ref in item[field])
                        parts.append(f'<p>{heading}</p><ul>{sources}</ul>')
                readings = (f'<details class="course-readings"><summary>Readings · {count} nguồn</summary>'
                            + "".join(parts) + '</details>')
            status = "Đã biên soạn" if ready else "Chưa biên soạn"
            raw_note = ''
            has_raw = (ROOT / "docs" / key).is_dir() and any((ROOT / "docs" / key).iterdir())
            if has_raw and not ready:
                raw_note = '<p class="raw-available">Có tài liệu trong repo; giáo trình chưa được biên soạn.</p>'
            theme = f'<span>{escape(item["theme"])}</span>' if item.get("theme") else ''
            row = f'''<li class="lesson{' lesson-pending' if not ready else ''}" id="outline-{key}">
              <span class="lesson-number" aria-label="Buổi {number}">{number}</span>
              <div class="lesson-body">{title}<details class="lesson-details"><summary aria-label="Chi tiết buổi {number}: {escape(item['title'], quote=True)}">Chi tiết</summary>
              <div class="lesson-detail-content"><p class="lesson-meta">{time}<span>{kind}</span>{theme}</p>
              <p class="lesson-desc">{escape(item['summary_vi'])}</p>{raw_note}
              <div class="course-source-links">{links}</div>{readings}</div></details></div>
              <div class="lesson-side"><span class="status">{status}</span></div>
            </li>'''
        groups.setdefault(item["week"], []).append(row)
    html = []
    for week, rows in groups.items():
        heading = f'Tuần {week}' if isinstance(week, int) else 'Cuối khóa'
        week_id = f'week-{week}' if isinstance(week, int) else 'week-finals'
        html.append(f'<div class="schedule-week" id="{week_id}"><h3 class="week-heading">{heading}</h3>'
                    + '<ol class="lesson-list">' + '\n'.join(rows) + '</ol></div>')
    jump_links = "".join(f'<a href="#week-{week}">Tuần {week}</a>' for week in groups if isinstance(week, int))
    jump_links += '<a href="#week-finals">Cuối khóa</a>'
    access = date.fromisoformat(outline["accessed_on"]).strftime("%d/%m/%Y")
    source = source_link(outline["source_url"], "Lịch CS329Z chính thức")
    return {"LESSONS": "\n".join(html), "READY_COUNT": str(len(completed)),
            "PENDING_COUNT": str(len(ids) - len(completed)), "SESSION_COUNT": str(len(ids)),
            "WEEK_LINKS": jump_links, "SCHEDULE_SOURCE": f'{source} · Fall 2026 · đối chiếu {access}'}


def build():
    build_knowledge()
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
        pdfs = sorted((ROOT / "docs" / source.stem).glob("*.pdf"))
        pdf = ROOT / "docs" / source.stem / "slides.pdf"
        if not pdf.is_file():
            if len(pdfs) != 1:
                raise ValueError(f"Expected one source PDF for {source.stem}")
            pdf = pdfs[0]
        substitutions = {"TITLE": escape(title), "DESCRIPTION": escape("Tài liệu tự học tiếng Việt CS329Z: " + title), "ARTICLE": article, "NAV": "\n".join(nav),
                         "PDF": quote(Path(os.path.relpath(pdf, output.parent)).as_posix()),
                         "DEMOS": ('\n<script src="../assets/js/lecture-02-demos.js" defer></script>'
                         if 'id="decoding-playground"' in article or 'id="kv-calculator"' in article else "")
                         + ('\n<script src="../assets/js/practice-labs.js" defer></script>'
                         if 'data-practice=' in article else "")}
        page = template
        for key, value in substitutions.items():
            page = page.replace("@@" + key + "@@", value)
        if re.search(r"@@[A-Z]+@@", page):
            raise ValueError("Unresolved template field")
        output.write_text(page, encoding="utf-8")
        catalog.append((source.stem, title))
    outline_fields = course_catalog(catalog)
    start = (f'<a class="primary-action" href="lectures/{catalog[0][0]}.html">Bắt đầu học <span aria-hidden="true">↗</span></a>'
             if catalog else '<a class="primary-action" href="#bai-hoc">Xem tài liệu nguồn</a>')
    home = (ROOT / "scripts/templates/index.html").read_text(encoding="utf-8")
    for key, value in {"START": start, **outline_fields}.items():
        home = home.replace("@@" + key + "@@", value)
    if re.search(r"@@[A-Z_]+@@", home):
        raise ValueError("Unresolved home template field")
    (SITE / "index.html").write_text(home, encoding="utf-8")
    print(f"Built {len(catalog)} lessons, {len(KNOWLEDGE)} knowledge pages and course index")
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
