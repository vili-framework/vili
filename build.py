#!/usr/bin/env python3
"""Build a standalone static HTML site from README.md with a fixed right TOC."""

from html import escape
from pathlib import Path
import re
import markdown_it

ROOT = Path(__file__).resolve().parent
SRC_MD = ROOT / "README.md"
OUT_HTML = ROOT / "index.html"


def github_slug(text: str) -> str:
    text = text.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", text)
    slug = re.sub(r"\s+", "-", slug)
    return slug


def render_inline_toc_html(inline_token) -> str:
    parts: list[str] = []
    for child in inline_token.children or []:
        if child.type == "code_inline":
            parts.append(f"<code>{escape(child.content)}</code>")
        elif child.type in ("text", "softbreak"):
            parts.append(escape(child.content if child.type == "text" else " "))
    return "".join(parts)


def render_markdown(src: str) -> tuple[str, list[tuple[int, str, str]], str]:
    md = markdown_it.MarkdownIt(
        "commonmark",
        {"html": True, "typographer": False},
    ).enable(["table", "strikethrough"])

    tokens = md.parse(src)
    slug_counts: dict[str, int] = {}
    toc: list[tuple[int, str, str]] = []
    doc_title = "Document"

    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            level = int(tok.tag[1])
            inline = tokens[i + 1]
            plain = "".join(
                c.content
                for c in (inline.children or [])
                if c.type in ("text", "code_inline")
            ).strip()
            if level == 1 and doc_title == "Document" and plain:
                doc_title = plain

            base = github_slug(plain)
            if base in slug_counts:
                slug_counts[base] += 1
                slug = f"{base}-{slug_counts[base]}"
            else:
                slug_counts[base] = 0
                slug = base

            tok.attrSet("id", slug)
            toc.append((level, slug, render_inline_toc_html(inline)))

    body_html = md.renderer.render(tokens, md.options, {})
    # Wrap tables for clean horizontal scrolling within the narrow content column
    body_html = body_html.replace("<table>", '<div class="table-wrap"><table>')
    body_html = body_html.replace("</table>", "</table></div>")
    return body_html, toc, doc_title


def build_toc_html(toc: list[tuple[int, str, str]]) -> str:
    items = [
        f'<a class="toc-link toc-l{level}" href="#{escape(slug)}">{label_html}</a>'
        for level, slug, label_html in toc
    ]
    return "\n        ".join(items)


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <style>
    :root {{
      --sidebar-width: 260px;
      --content-width: 680px;
      --bg: #ffffff;
      --text: #24292f;
      --text-muted: #57606a;
      --link: #0969da;
      --border: #eaecef;
      --border-strong: #d0d7de;
      --code-bg: #f6f8fa;
      --toc-active-bg: #f3f6fa;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
    }}

    html {{
      scroll-behavior: smooth;
    }}

    body {{
      margin: 0;
      padding: 0;
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
      font-size: 15px;
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
    }}

    /* Right fixed Table of Contents */
    .toc-sidebar {{
      position: fixed;
      top: 0;
      right: 0;
      bottom: 0;
      width: var(--sidebar-width);
      background: var(--bg);
      overflow-y: auto;
      padding: 16px 12px 32px 12px;
      z-index: 20;
    }}

    .toc-sidebar::-webkit-scrollbar {{
      width: 8px;
    }}

    .toc-sidebar::-webkit-scrollbar-track {{
      background: #f5f5f5;
    }}

    .toc-sidebar::-webkit-scrollbar-thumb {{
      background: #c8ccd0;
      border-radius: 4px;
    }}

    .toc-sidebar::-webkit-scrollbar-thumb:hover {{
      background: #a8adb3;
    }}

    .toc-nav {{
      display: flex;
      flex-direction: column;
      gap: 1px;
    }}

    .toc-link {{
      display: block;
      color: var(--link);
      text-decoration: none;
      font-size: 13px;
      line-height: 1.4;
      padding: 4px 8px;
      border-radius: 4px;
      word-break: break-word;
    }}

    .toc-link:hover {{
      text-decoration: underline;
    }}

    .toc-link.active {{
      background: var(--toc-active-bg);
      font-weight: 600;
    }}

    .toc-link code {{
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
      font-size: 0.92em;
      background: transparent;
      padding: 0;
    }}

    .toc-l1 {{
      padding-left: 8px;
    }}

    .toc-l2 {{
      padding-left: 20px;
    }}

    .toc-l3 {{
      padding-left: 34px;
    }}

    /* Main narrow centered content */
    .page-main {{
      margin-right: var(--sidebar-width);
      padding: 40px 32px 96px 32px;
      min-height: 100vh;
    }}

    .markdown-body {{
      max-width: var(--content-width);
      margin: 0 auto;
    }}

    .markdown-body h1,
    .markdown-body h2,
    .markdown-body h3,
    .markdown-body h4 {{
      color: #1f2328;
      font-weight: 600;
      line-height: 1.25;
      scroll-margin-top: 20px;
    }}

    .markdown-body h1 {{
      font-size: 2em;
      margin: 0 0 0.75em 0;
    }}

    .markdown-body h2 {{
      font-size: 1.5em;
      margin: 1.6em 0 0.65em 0;
      padding-bottom: 0.3em;
      border-bottom: 1px solid var(--border);
    }}

    .markdown-body h3 {{
      font-size: 1.2em;
      margin: 1.4em 0 0.5em 0;
    }}

    .markdown-body p {{
      margin: 0 0 1em 0;
    }}

    .markdown-body a {{
      color: var(--link);
      text-decoration: none;
    }}

    .markdown-body a:hover {{
      text-decoration: underline;
    }}

    .markdown-body ul,
    .markdown-body ol {{
      margin: 0 0 1em 0;
      padding-left: 1.75em;
    }}

    .markdown-body li {{
      margin: 0.35em 0;
    }}

    .markdown-body li > p {{
      margin: 0 0 0.5em 0;
    }}

    .markdown-body li > p:last-child {{
      margin-bottom: 0;
    }}

    .markdown-body code {{
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
      font-size: 0.88em;
      background: var(--code-bg);
      padding: 0.18em 0.4em;
      border-radius: 5px;
    }}

    .markdown-body pre {{
      background: var(--code-bg);
      padding: 14px 16px;
      border-radius: 6px;
      overflow-x: auto;
      line-height: 1.45;
      margin: 0 0 1em 0;
    }}

    .markdown-body pre code {{
      background: transparent;
      padding: 0;
      font-size: 0.85em;
    }}

    .markdown-body blockquote {{
      margin: 0 0 1em 0;
      padding: 0 1em;
      color: var(--text-muted);
      border-left: 0.25em solid var(--border-strong);
    }}

    .markdown-body hr {{
      border: 0;
      border-top: 1px solid var(--border);
      margin: 1.5em 0;
    }}

    .table-wrap {{
      width: 100%;
      overflow-x: auto;
      margin: 0 0 1.25em 0;
    }}

    .markdown-body table {{
      border-collapse: collapse;
      width: 100%;
      font-size: 14px;
    }}

    .markdown-body th,
    .markdown-body td {{
      border: 1px solid var(--border-strong);
      padding: 6px 12px;
      text-align: left;
      vertical-align: top;
    }}

    .markdown-body th {{
      background: var(--code-bg);
      font-weight: 600;
    }}

    .markdown-body tbody tr:nth-child(2n) {{
      background: #f9fafb;
    }}

    /* Mobile TOC toggle */
    .toc-toggle {{
      display: none;
      position: fixed;
      top: 12px;
      right: 12px;
      z-index: 30;
      background: var(--bg);
      color: var(--text);
      border: 1px solid var(--border-strong);
      border-radius: 6px;
      padding: 6px 10px;
      font-size: 13px;
      cursor: pointer;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    }}

    .toc-backdrop {{
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.25);
      z-index: 15;
    }}

    @media (max-width: 900px) {{
      .toc-toggle {{
        display: inline-block;
      }}

      .toc-sidebar {{
        transform: translateX(100%);
        transition: transform 0.2s ease;
        border-left: 1px solid var(--border);
        padding-top: 52px;
      }}

      body.toc-open .toc-sidebar {{
        transform: translateX(0);
      }}

      body.toc-open .toc-backdrop {{
        display: block;
      }}

      .page-main {{
        margin-right: 0;
        padding: 56px 20px 80px 20px;
      }}

      .markdown-body h1,
      .markdown-body h2,
      .markdown-body h3,
      .markdown-body h4 {{
        scroll-margin-top: 56px;
      }}
    }}
  </style>
</head>
<body>
  <button class="toc-toggle" id="tocToggle" type="button" aria-label="Toggle table of contents">Contents</button>
  <div class="toc-backdrop" id="tocBackdrop"></div>

  <aside class="toc-sidebar" aria-label="Table of contents">
    <nav class="toc-nav" id="tocNav">
        {toc_html}
    </nav>
  </aside>

  <main class="page-main">
    <article class="markdown-body">
{body_html}
    </article>
  </main>

  <script>
    (function () {{
      const toggle = document.getElementById("tocToggle");
      const backdrop = document.getElementById("tocBackdrop");
      const tocLinks = Array.from(document.querySelectorAll(".toc-link"));
      const headings = tocLinks
        .map((link) => document.getElementById(link.getAttribute("href").slice(1)))
        .filter(Boolean);

      function closeToc() {{
        document.body.classList.remove("toc-open");
      }}

      toggle.addEventListener("click", () => {{
        document.body.classList.toggle("toc-open");
      }});
      backdrop.addEventListener("click", closeToc);
      tocLinks.forEach((link) => link.addEventListener("click", closeToc));

      // Highlight current section in TOC on scroll
      let activeId = null;
      const linkById = new Map(
        tocLinks.map((link) => [link.getAttribute("href").slice(1), link])
      );

      function updateActive() {{
        const scrollPos = window.scrollY + 80;
        let current = headings[0];
        for (const h of headings) {{
          if (h.offsetTop <= scrollPos) {{
            current = h;
          }} else {{
            break;
          }}
        }}
        if (current && current.id !== activeId) {{
          if (activeId && linkById.has(activeId)) {{
            linkById.get(activeId).classList.remove("active");
          }}
          activeId = current.id;
          const activeLink = linkById.get(activeId);
          if (activeLink) {{
            activeLink.classList.add("active");
            activeLink.scrollIntoView({{ block: "nearest" }});
          }}
        }}
      }}

      window.addEventListener("scroll", updateActive, {{ passive: true }});
      updateActive();
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    src = SRC_MD.read_text(encoding="utf-8")
    body_html, toc, title = render_markdown(src)
    html = TEMPLATE.format(
        title=escape(title),
        toc_html=build_toc_html(toc),
        body_html=body_html,
    )
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Built {OUT_HTML.name} ({len(html):,} bytes, {len(toc)} TOC entries)")


if __name__ == "__main__":
    main()
