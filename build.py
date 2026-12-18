#!/usr/bin/env python3
"""Build standalone HTML document pages (spec.html and pitch.html) with a top nav bar and fixed right TOC."""

from html import escape
from pathlib import Path
import re
import markdown_it

ROOT = Path(__file__).resolve().parent

PAGES = [
    {
        "src": ROOT / "spec.md",
        "out": ROOT / "spec.html",
        "key": "spec",
        "title_suffix": "Vili",
        "description": "The complete public contract of Vili 0.1.0 (14 chapters, 676 atomic single-sentence rules).",
    },
    {
        "src": ROOT / "pitch.md",
        "out": ROOT / "pitch.html",
        "key": "pitch",
        "title_suffix": "Vision & Partner Pitch",
        "description": "Apps where people and AI characters act together. Open source, with no backend to write.",
    },
]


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


def rewrite_local_md_links(html: str) -> str:
    return re.sub(
        r'href="(spec|pitch)\.md(#[^"]*)?"',
        lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"',
        html,
    )


def render_markdown(src: str) -> tuple[str, list[tuple[int, str, str]], str]:
    md = markdown_it.MarkdownIt(
        "commonmark",
        {"html": True, "typographer": False},
    ).enable(["table", "strikethrough"])

    tokens = md.parse(src)
    slug_counts: dict[str, int] = {}
    toc: list[tuple[int, str, str]] = []
    doc_title = "Vili"

    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            level = int(tok.tag[1])
            inline = tokens[i + 1]
            plain = "".join(
                c.content
                for c in (inline.children or [])
                if c.type in ("text", "code_inline")
            ).strip()
            if level == 1 and doc_title == "Vili" and plain:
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
    body_html = body_html.replace("<table>", '<div class="table-wrap"><table>')
    body_html = body_html.replace("</table>", "</table></div>")
    body_html = rewrite_local_md_links(body_html)
    return body_html, toc, doc_title


def build_toc_html(toc: list[tuple[int, str, str]]) -> str:
    items = [
        f'<a class="toc-link toc-l{level}" href="#{escape(slug)}">{label_html}</a>'
        for level, slug, label_html in toc
    ]
    return "\n        ".join(items)


def build_nav_html(active_key: str) -> str:
    pitch_current = ' aria-current="page"' if active_key == "pitch" else ""
    spec_current = ' aria-current="page"' if active_key == "spec" else ""
    return f"""<header class="doc-bar">
      <div class="doc-bar-inner">
        <a class="doc-brand" href="index.html" aria-label="Vili home">
          <svg viewBox="0 0 48 48" width="32" height="32" aria-hidden="true">
            <rect x="2" y="2" width="44" height="44" rx="11" fill="var(--accent-soft)"/>
            <path d="M14 14.5 L24 34.5 L29.3 23.9" fill="none" stroke="var(--heading)" stroke-width="5.4" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="33.9" cy="14.8" r="3" fill="var(--accent)"/>
          </svg>
          <span>Vili</span>
          <span class="doc-badge">Coming soon</span>
        </a>
        <nav class="doc-links" aria-label="Site navigation">
          <a href="index.html">Home</a>
          <a href="pitch.html"{pitch_current}>Vision &amp; Pitch</a>
          <a href="spec.html"{spec_current}>0.1.0 Spec</a>
          <a href="https://libretto-protocol.github.io/libretto/">Libretto &#8599;</a>
          <button type="button" class="theme-toggle" data-theme-toggle aria-label="Switch to dark theme" title="Switch to dark theme">
            <svg class="theme-icon-moon" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
            <svg class="theme-icon-sun" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M4.93 4.93l1.77 1.77M17.3 17.3l1.77 1.77M2 12h2.5M19.5 12H22M4.93 19.07l1.77-1.77M17.3 6.7l1.77-1.77"/></svg>
          </button>
        </nav>
      </div>
    </header>"""


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="icon.svg" type="image/svg+xml">
  <link rel="icon" href="icon.png" type="image/png" sizes="1024x1024">
  <link rel="apple-touch-icon" href="icon-github.png">
  <script src="theme.js"></script>
  <style>
    :root {{
      color-scheme: light;
      --sidebar-width: 268px;
      --content-width: 690px;
      --bg: #ffffff;
      --surface: #f8f9fb;
      --text: #24292f;
      --heading: #1f2328;
      --text-muted: #57606a;
      --link: #2b4acb;
      --accent: #3b5bdb;
      --accent-soft: #eef2ff;
      --border: #eaecef;
      --border-strong: #d0d7de;
      --code-bg: #f6f8fa;
      --toc-active-bg: #eef2ff;
      --row-alt: #f9fafb;
      --scroll-track: #f5f5f5;
      --scroll-thumb: #c8ccd0;
    }}

    :root[data-theme='dark'] {{
      color-scheme: dark;
      --bg: #121316;
      --surface: #191b20;
      --text: #e3e5e8;
      --heading: #f3f4f6;
      --text-muted: #9aa1ac;
      --link: #8ea4ff;
      --accent: #8ea4ff;
      --accent-soft: #1e2640;
      --border: #262930;
      --border-strong: #343842;
      --code-bg: #1b1e24;
      --toc-active-bg: #1e2640;
      --row-alt: #16181d;
      --scroll-track: #16181d;
      --scroll-thumb: #383d47;
    }}

    :root[data-theme='light'] {{
      color-scheme: light;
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
      font-size: 15.5px;
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
    }}

    /* Top site navigation bar */
    .doc-bar {{
      max-width: var(--content-width);
      margin: 0 auto 32px auto;
      padding-bottom: 16px;
      border-bottom: 1px solid var(--border);
    }}

    .doc-bar-inner {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px 20px;
    }}

    .doc-brand {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      color: var(--heading);
      font-weight: 650;
      font-size: 16px;
      text-decoration: none;
    }}

    .doc-badge {{
      display: inline-block;
      padding: 2px 8px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent);
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }}

    .doc-links {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px 16px;
      font-size: 14px;
    }}

    .doc-links a {{
      color: var(--text-muted);
      text-decoration: none;
    }}

    .doc-links a:hover,
    .doc-links a[aria-current="page"] {{
      color: var(--heading);
      font-weight: 600;
    }}

    .theme-toggle {{
      display: inline-grid;
      place-items: center;
      width: 30px;
      height: 30px;
      padding: 0;
      border: 1px solid var(--border-strong);
      border-radius: 6px;
      background: var(--surface);
      color: var(--text-muted);
      cursor: pointer;
    }}

    .theme-toggle:hover {{
      color: var(--heading);
      border-color: var(--text-muted);
    }}

    .theme-toggle:focus-visible {{
      outline: 2px solid var(--accent);
      outline-offset: 2px;
    }}

    :root[data-theme='dark'] .theme-icon-moon,
    :root:not([data-theme='dark']) .theme-icon-sun {{
      display: none;
    }}

    /* Right fixed Table of Contents */
    .toc-sidebar {{
      position: fixed;
      top: 0;
      right: 0;
      bottom: 0;
      width: var(--sidebar-width);
      background: var(--bg);
      border-left: 1px solid var(--border);
      overflow-y: auto;
      padding: 18px 12px 32px 12px;
      z-index: 20;
    }}

    .toc-sidebar::-webkit-scrollbar {{
      width: 8px;
    }}

    .toc-sidebar::-webkit-scrollbar-track {{
      background: var(--scroll-track);
    }}

    .toc-sidebar::-webkit-scrollbar-thumb {{
      background: var(--scroll-thumb);
      border-radius: 4px;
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
      font-weight: 600;
    }}

    .toc-l2 {{
      padding-left: 18px;
    }}

    .toc-l3 {{
      padding-left: 32px;
    }}

    /* Main narrow centered content */
    .page-main {{
      margin-right: var(--sidebar-width);
      padding: 24px 32px 96px 32px;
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
      color: var(--heading);
      font-weight: 600;
      line-height: 1.25;
      scroll-margin-top: 20px;
    }}

    .markdown-body h1 {{
      font-size: 2.1em;
      margin: 0 0 0.5em 0;
    }}

    .markdown-body h2 {{
      font-size: 1.5em;
      margin: 1.75em 0 0.65em 0;
      padding-bottom: 0.3em;
      border-bottom: 1px solid var(--border);
    }}

    .markdown-body h3 {{
      font-size: 1.2em;
      margin: 1.45em 0 0.5em 0;
    }}

    .markdown-body p {{
      margin: 0 0 1.05em 0;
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
      margin: 0 0 1.05em 0;
      padding-left: 1.65em;
    }}

    .markdown-body li {{
      margin: 0.4em 0;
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
      margin: 0 0 1.1em 0;
    }}

    .markdown-body pre code {{
      background: transparent;
      padding: 0;
      font-size: 0.85em;
    }}

    .markdown-body blockquote {{
      margin: 0 0 1.1em 0;
      padding: 0.1em 1em;
      color: var(--text-muted);
      border-left: 0.25em solid var(--border-strong);
    }}

    .markdown-body hr {{
      border: 0;
      border-top: 1px solid var(--border);
      margin: 1.75em 0;
    }}

    .table-wrap {{
      width: 100%;
      overflow-x: auto;
      margin: 0 0 1.35em 0;
    }}

    .markdown-body table {{
      border-collapse: collapse;
      width: 100%;
      font-size: 14px;
    }}

    .markdown-body th,
    .markdown-body td {{
      border: 1px solid var(--border-strong);
      padding: 8px 12px;
      text-align: left;
      vertical-align: top;
    }}

    .markdown-body th {{
      background: var(--code-bg);
      font-weight: 600;
    }}

    .markdown-body tbody tr:nth-child(2n) {{
      background: var(--row-alt);
    }}

    /* Pitch diagrams */
    .pitch-diagram {{
      margin: 1.5em 0;
      padding: 18px 20px;
      border: 1px solid var(--border-strong);
      border-radius: 10px;
      background: var(--surface);
    }}

    .pitch-diagram-title {{
      font-size: 12px;
      font-weight: 650;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--text-muted);
      margin-bottom: 12px;
    }}

    .pitch-diagram-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 10px;
    }}

    .pitch-diagram-box {{
      display: flex;
      flex-direction: column;
      gap: 4px;
      padding: 12px;
      border: 1px solid var(--border-strong);
      border-radius: 8px;
      background: var(--bg);
      font-size: 13.5px;
      line-height: 1.45;
    }}

    .pitch-diagram-box span {{
      color: var(--text-muted);
      font-size: 12.5px;
    }}

    .pitch-diagram-arrow {{
      text-align: center;
      font-size: 13px;
      color: var(--accent);
      margin: 12px 0;
    }}

    .pitch-diagram-faces {{
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 8px;
    }}

    .pitch-diagram-faces > span {{
      padding: 5px 11px;
      border-radius: 999px;
      border: 1px solid var(--border-strong);
      background: var(--bg);
      font-size: 12.5px;
      font-weight: 500;
    }}

    .pitch-diagram-split {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }}

    .pitch-diagram-pane {{
      padding: 14px 16px;
      border: 1px solid var(--border-strong);
      border-radius: 8px;
      background: var(--bg);
      font-size: 13.5px;
    }}

    .pitch-diagram-pane.accent {{
      border-color: var(--accent);
      background: var(--accent-soft);
    }}

    .pitch-diagram-pane ul {{
      margin: 8px 0 0 0;
      padding-left: 1.25em;
    }}

    .pitch-diagram-pane li {{
      margin: 0.3em 0;
    }}

    /* App preview screenshots in Pitch */
    .pitch-shots {{
      display: grid;
      gap: 12px;
      margin: 1.25em 0;
    }}

    .pitch-shots.phones {{
      grid-template-columns: repeat(2, minmax(0, 190px));
    }}

    .pitch-shots.screens {{
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }}

    .markdown-body a.pitch-shot {{
      display: flex;
      flex-direction: column;
      gap: 6px;
      padding: 8px;
      border: 1px solid var(--border-strong);
      border-radius: 8px;
      background: var(--surface);
      color: var(--text-muted);
      font-size: 12.5px;
      line-height: 1.35;
      text-decoration: none;
      transition: border-color 0.15s ease, transform 0.15s ease;
    }}

    .markdown-body a.pitch-shot:hover {{
      border-color: var(--accent);
      color: var(--heading);
      text-decoration: none;
      transform: translateY(-1px);
    }}

    .pitch-shot img {{
      display: block;
      width: 100%;
      height: auto;
      border-radius: 5px;
      border: 1px solid var(--border);
    }}

    @media (max-width: 640px) {{
      .pitch-diagram-grid,
      .pitch-diagram-split,
      .pitch-shots.screens {{
        grid-template-columns: 1fr;
      }}
    }}

    /* Footer below document */
    .doc-foot {{
      max-width: var(--content-width);
      margin: 56px auto 0 auto;
      padding-top: 20px;
      border-top: 1px solid var(--border);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 12px;
      font-size: 13.5px;
      color: var(--text-muted);
    }}

    .doc-foot-links {{
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
    }}

    .doc-foot-links a {{
      color: var(--text-muted);
      text-decoration: underline;
      text-underline-offset: 3px;
    }}

    .doc-foot-links a:hover {{
      color: var(--heading);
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
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.12);
    }}

    .toc-backdrop {{
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.35);
      z-index: 15;
    }}

    @media (max-width: 960px) {{
      .toc-toggle {{
        display: inline-block;
      }}

      .doc-bar {{
        padding-right: 76px;
      }}

      .toc-sidebar {{
        transform: translateX(100%);
        transition: transform 0.2s ease;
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
        padding: 20px 20px 80px 20px;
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
    {nav_html}
    <article class="markdown-body">
{body_html}
    </article>
    <footer class="doc-foot">
      <span>Vili · Coming soon</span>
      <nav class="doc-foot-links" aria-label="Footer links">
        <a href="index.html">Vili home</a>
        <a href="pitch.html">Vision &amp; Pitch</a>
        <a href="spec.html">0.1.0 Spec</a>
        <a href="https://gwn.github.io/the-cabinet/">The Cabinet</a>
        <a href="https://gwn.github.io/the-marshal/">The War Room</a>
        <a href="https://libretto-protocol.github.io/libretto/">Libretto</a>
        <a href="mailto:info@vili.pub">info@vili.pub</a>
      </nav>
    </footer>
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

      let activeId = null;
      const linkById = new Map(
        tocLinks.map((link) => [link.getAttribute("href").slice(1), link])
      );

      function updateActive() {{
        const scrollPos = window.scrollY + 90;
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


def build_page(cfg: dict) -> None:
    src = cfg["src"].read_text(encoding="utf-8")
    body_html, toc, doc_title = render_markdown(src)
    full_title = f"{doc_title} · {cfg['title_suffix']}"
    html = TEMPLATE.format(
        title=escape(full_title),
        description=escape(cfg["description"]),
        nav_html=build_nav_html(cfg["key"]),
        toc_html=build_toc_html(toc),
        body_html=body_html,
    )
    cfg["out"].write_text(html, encoding="utf-8")
    print(f"Built {cfg['out'].name} ({len(html):,} bytes, {len(toc)} TOC entries)")


def main() -> None:
    for cfg in PAGES:
        build_page(cfg)


if __name__ == "__main__":
    main()
