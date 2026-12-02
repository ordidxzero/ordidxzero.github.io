#!/usr/bin/env python3
"""publications.yaml → content/_index.md, content/publications/_index.md

Replaces the region between the markers below in each target file.
    <!-- publications:start -->
    <!-- publications:end -->
"""

import html
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "publications.yaml"
HOME = ROOT / "content" / "_index.md"
PUBLICATIONS = ROOT / "content" / "publications" / "_index.md"

START = "<!-- publications:start -->"
END = "<!-- publications:end -->"

EMPTY = '<div class="empty-img">{{< image src="/empty.png" alt="Empty" title="Empty" loading="lazy" >}}</div>'

MARKS = {"*": "Equal contribution", "†": "Corresponding author"}

# lucide icons (https://lucide.dev), MIT
ICONS = {
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/>'
    '<path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "play": '<polygon points="6 3 20 12 6 21 6 3"/>',
    "slides": '<path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/>',
    "link": '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    "trophy": '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/>'
    '<path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/>'
    '<path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/>'
    '<path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
    "chart": '<path d="M18 20V10"/><path d="M12 20V4"/><path d="M6 20v-6"/>',
}

# links: 의 key → (버튼 라벨, 아이콘). 여기 없는 key는 key 이름 그대로 + link 아이콘
LINKS = {
    "arxiv": ("arXiv", "file"),
    "pdf": ("PDF", "file"),
    "paper": ("Paper", "file"),
    "code": ("Code", "code"),
    "project": ("Project", "globe"),
    "video": ("Video", "play"),
    "slides": ("Slides", "slides"),
    "poster": ("Poster", "slides"),
    "challenge": ("Challenge", "globe"),
    "leaderboard": ("Leaderboard", "chart"),
}

TYPES = {"conference", "journal", "preprint", "competition"}


def esc(value):
    return html.escape(str(value).strip())


def icon(name, cls="pub-icon"):
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        f"{ICONS[name]}</svg>"
    )


def split_mark(author):
    """'Yujun Heo*' → ('Yujun Heo', '*')"""
    name = author.rstrip("".join(MARKS))
    return name.strip(), author[len(name):]


def render_authors(authors, me):
    parts = []
    for author in authors:
        name, mark = split_mark(str(author))
        text = esc(name)
        if name in me:
            text = f"<strong>{text}</strong>"
        if mark:
            text += f"<sup>{esc(mark)}</sup>"
        parts.append(text)
    if len(parts) <= 2:
        return " and ".join(parts)
    return ", ".join(parts[:-1]) + ", and " + parts[-1]


def render_badges(pub):
    badges = []
    if pub.get("venue"):
        kind = pub.get("type") if pub.get("type") in ("preprint", "competition") else "venue"
        badges.append(f'<span class="pub-badge pub-badge-{kind}">{esc(pub["venue"])}</span>')
    if pub.get("award"):
        badges.append(
            f'<span class="pub-badge pub-badge-award">'
            f'{icon("trophy", "pub-badge-icon")}{esc(pub["award"])}</span>'
        )
    if pub.get("highlight"):
        badges.append(f'<span class="pub-badge pub-badge-highlight">{esc(pub["highlight"])}</span>')
    if pub.get("status"):
        badges.append(f'<span class="pub-badge pub-badge-status">{esc(pub["status"])}</span>')
    return f'<div class="pub-badges">{"".join(badges)}</div>' if badges else ""


def render_pub(pub, uid, me):
    for field in ("title", "authors"):
        if not pub.get(field):
            sys.exit(f"publications.yaml: '{pub.get('title', '?')}' 항목에 '{field}'가 없습니다.")
    if pub.get("type") and pub["type"] not in TYPES:
        sys.exit(
            f"publications.yaml: '{pub['title']}' 항목의 type '{pub['type']}'을(를) 알 수 없습니다. "
            f"({' | '.join(sorted(TYPES))})"
        )

    lines = ['<div class="pub-item">', render_badges(pub)]
    lines.append(f'<div class="pub-title">{esc(pub["title"])}</div>')
    lines.append(f'<div class="pub-authors">{render_authors(pub["authors"], me)}</div>')
    if pub.get("citation"):
        lines.append(f'<div class="pub-citation">{esc(pub["citation"])}</div>')

    abstract = str(pub.get("abstract") or "").strip()
    links = pub.get("links") or {}
    if abstract:
        lines.append(f'<input type="checkbox" id="{uid}" class="pub-abstract-toggle hidden" />')
    if abstract or links:
        lines.append('<div class="pub-links">')
        if abstract:
            lines.append(f'<label for="{uid}" class="pub-button">{icon("chevron")}Abstract</label>')
        for key, url in links.items():
            if not url:
                continue
            label, icon_name = LINKS.get(str(key).lower(), (str(key), "link"))
            lines.append(
                f'<a class="pub-button" href="{esc(url)}" target="_blank" rel="noopener">'
                f"{icon(icon_name)}{esc(label)}</a>"
            )
        lines.append("</div>")
    if abstract:
        # 빈 줄이 있으면 Markdown의 raw HTML 블록이 끊기므로 문단은 <br>로 잇는다
        paragraphs = [esc(p) for p in re.split(r"\n\s*\n", abstract)]
        lines.append(f'<div class="pub-abstract">{"<br><br>".join(paragraphs)}</div>')
    lines.append("</div>")
    return "\n".join(line for line in lines if line)


def render_list(pubs, prefix, me):
    if not pubs:
        return EMPTY

    items = [render_pub(pub, f"{prefix}-abstract-{i}", me) for i, pub in enumerate(pubs)]
    used = {split_mark(str(a))[1] for pub in pubs for a in pub["authors"]}
    notes = [f"<sup>{esc(m)}</sup> {text}" for m, text in MARKS.items() if any(m in u for u in used)]

    lines = ['<div class="pub-list">', *items, "</div>"]
    if notes:
        lines.append(f'<div class="pub-notes">{"<br>".join(notes)}</div>')
    return "\n".join(lines)


def replace_block(path, body):
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit(f"{path.relative_to(ROOT)}: '{START}' / '{END}' 마커를 찾을 수 없습니다.")
    updated = pattern.sub(lambda _: f"{START}\n{body}\n{END}", text, count=1)
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        print(f"updated {path.relative_to(ROOT)}")
    else:
        print(f"unchanged {path.relative_to(ROOT)}")


def main():
    data = yaml.safe_load(SOURCE.read_text(encoding="utf-8")) or {}
    me = data.get("me") or []
    me = {me} if isinstance(me, str) else set(me)
    pubs = data.get("publications") or []

    selected = [p for p in pubs if p.get("selected")]
    home = render_list(selected, "home", me)
    if len(pubs) > len(selected):
        home += '\n<a class="pub-more" href="/publications/">See all publications →</a>'

    replace_block(HOME, home)
    replace_block(PUBLICATIONS, render_list(pubs, "pub", me))


if __name__ == "__main__":
    main()
