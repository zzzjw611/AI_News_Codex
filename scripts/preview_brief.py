#!/usr/bin/env python3
"""Generate a lightweight HTML preview from the daily markdown brief."""
from __future__ import annotations

from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "marketer_daily_brief_2026-04-23.md"
OUT = ROOT / "dist" / "brief.html"


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    return text


def to_html(md: str) -> str:
    lines = md.splitlines()
    parts: list[str] = []
    in_ul = False
    in_ol = False
    in_blockquote = False

    def close_lists() -> None:
        nonlocal in_ul, in_ol
        if in_ul:
            parts.append("</ul>")
            in_ul = False
        if in_ol:
            parts.append("</ol>")
            in_ol = False

    for raw in lines:
        line = raw.rstrip()
        if not line:
            close_lists()
            if in_blockquote:
                parts.append("</blockquote>")
                in_blockquote = False
            continue

        if line == "---":
            close_lists()
            if in_blockquote:
                parts.append("</blockquote>")
                in_blockquote = False
            parts.append("<hr />")
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            close_lists()
            if in_blockquote:
                parts.append("</blockquote>")
                in_blockquote = False
            level = len(m.group(1))
            parts.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            continue

        m = re.match(r"^\d+\.\s+(.*)$", line)
        if m:
            if in_ul:
                parts.append("</ul>")
                in_ul = False
            if not in_ol:
                parts.append("<ol>")
                in_ol = True
            parts.append(f"<li>{inline(m.group(1))}</li>")
            continue

        m = re.match(r"^[-*]\s+(.*)$", line)
        if m:
            if in_ol:
                parts.append("</ol>")
                in_ol = False
            if not in_ul:
                parts.append("<ul>")
                in_ul = True
            parts.append(f"<li>{inline(m.group(1))}</li>")
            continue

        m = re.match(r"^>\s?(.*)$", line)
        if m:
            close_lists()
            if not in_blockquote:
                parts.append("<blockquote>")
                in_blockquote = True
            parts.append(f"<p>{inline(m.group(1))}</p>")
            continue

        close_lists()
        if in_blockquote:
            parts.append("</blockquote>")
            in_blockquote = False
        parts.append(f"<p>{inline(line)}</p>")

    close_lists()
    if in_blockquote:
        parts.append("</blockquote>")

    body = "\n".join(parts)
    return f"""<!doctype html>
<html lang=\"zh-CN\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width,initial-scale=1\" />
  <title>AI Marketer 每日情报简报预览</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; margin: 0; background:#f7f7f8; color:#111; }}
    main {{ max-width: 860px; margin: 24px auto; background: #fff; border:1px solid #e5e7eb; border-radius: 12px; padding: 28px; line-height: 1.7; }}
    h1,h2,h3,h4 {{ line-height: 1.35; margin-top: 1.2em; }}
    code {{ background: #f3f4f6; padding: 2px 6px; border-radius: 6px; }}
    hr {{ border: none; border-top: 1px solid #e5e7eb; margin: 1.2em 0; }}
    blockquote {{ margin: 1em 0; padding: .6em 1em; border-left: 4px solid #d1d5db; background: #f9fafb; }}
  </style>
</head>
<body>
  <main>
{body}
  </main>
</body>
</html>"""


def main() -> None:
    md = SRC.read_text(encoding="utf-8")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(to_html(md), encoding="utf-8")
    print(f"Generated: {OUT}")


if __name__ == "__main__":
    main()
