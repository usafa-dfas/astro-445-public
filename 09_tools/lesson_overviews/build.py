#!/usr/bin/env python3
"""Put the lesson overviews into the lesson apps.

    python 09_tools/lesson_overviews/build.py            every app that has an overview
    python 09_tools/lesson_overviews/build.py --check    change nothing; exit 1 if an app is out of date

Each app's overview is in overviews/<app>.html. The look and behavior they share are in lesson.css and
lesson.js. This script writes all three into <app>/index.html, between <lesson:...> markers, so every app
stays one self-contained file. Never edit between those markers: the next build overwrites it.

Overviews are HTML with five shortcuts:
  $...$ and $$...$$            LaTeX math, turned into MathML (needs pandoc: https://pandoc.org)
  <sec id nav title>...</sec>  a section, with its short name for the list on the left
  <step title do tag>          a "Try this" step: <p>, then <predict> and <watch>. do lists what to click or set
  <quiz ans>                   a question: <q>, several <o>, then <why>. ans counts from 0
  <arrow/>                     inside an SVG, defines the arrowhead used as marker-end="url(#ah)"
A letter typed with a bar, hat or dot (as in ω̄ or b̂₁) is set as math too.
The first line of the file is a comment with the lesson, topic and subtitle, separated by |."""
import html, pathlib, re, subprocess, sys, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2.5C3.8 1.7 6 1.8 7.5 3v10.5C6 12.4 3.8 12.3 2 13.1z'
        'M14 2.5c-1.8-.8-4-.7-5.5.5v10.5c1.5-1.1 3.7-1.2 5.5-.4z"/></svg>')


ARROW = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0,0L10,5L0,10z" fill="context-stroke"/></marker></defs>')


def attrs(s):
    return {k: v for k, v in re.findall(r'(\w+)="([^"]*)"', s)}


def mathml(formulas):
    """LaTeX to MathML, all formulas in one pandoc run. Each item is (text, is_display)."""
    if not formulas:
        return []
    md = "\n\n".join(f"$${t.strip()}$$" if d else f"${t.strip()}$" for t, d in formulas)
    out = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--mathml"], input=md, text=True,
                         encoding="utf8", capture_output=True, check=True)
    if out.stderr.strip():
        sys.exit("pandoc could not read a formula:\n" + out.stderr)
    found = re.findall(r"<math.*?</math>", out.stdout, re.S)
    if len(found) != len(formulas):
        sys.exit(f"{len(formulas)} formulas went in and {len(found)} came out: look for a stray $")
    # drop the LaTeX copy pandoc keeps inside each formula
    return [re.sub(r"<annotation.*?</annotation>", "", m, flags=re.S).replace("<semantics>", "").replace("</semantics>", "")
            for m in found]


def marked(src):
    """Letters typed with a bar, hat or dot (\u03c9\u0304, b\u0302\u2081) become math, because text fonts put the mark in the wrong place."""
    name = {"\u0304": "bar", "\u0302": "hat", "\u0307": "dot"}

    def one(m):
        base = "\\omega" if m[1] == "\u03c9" else m[1]
        low = "_" + chr(ord(m[3]) - 0x2080 + 48) if m[3] else ""
        return f"$\\{name[m[2]]} {base}{low}$"

    parts = re.split(r"(<svg.*?</svg>|\$\$.+?\$\$|\$[^$]+?\$|<[^>]*>)", src, flags=re.S)
    return "".join(p if i % 2 else re.sub("([A-Za-z\u03c9])([\u0304\u0302\u0307])([\u2080-\u2089]?)", one, unicodedata.normalize("NFD", p) if re.search("[\u00e2\u016b]", p) else p)
                   for i, p in enumerate(parts))


def expand(src):
    """Turn the shortcuts into plain HTML."""
    src = marked(src)
    def step(m):
        a, inner = attrs(m[1]), m[2]
        tag = f' <span class="tag">{a["tag"]}</span>' if "tag" in a else ""
        inner = re.sub(r"<predict>(.*?)</predict>", r'<p class="predict"><span class="lo-lbl">Predict</span><span class="q">\1</span></p>', inner, flags=re.S)
        inner = re.sub(r"<watch>(.*?)</watch>", r'<div class="watch">\1</div>', inner, flags=re.S)
        return (f'<li class="step" data-do="{a["do"]}"><h4>{a["title"]}{tag}</h4>{inner.strip()}'
                '<div class="step-act"><button class="btn load" type="button">Load this setup</button>'
                '<span class="note">Then make your prediction and press Play.</span></div></li>')

    def quiz(m):
        inner = re.sub(r"<q>(.*?)</q>", r'<p class="qq">\1</p><div class="opts">', m[2], flags=re.S)
        inner = re.sub(r"<o>(.*?)</o>", r'<button class="btn opt" type="button"><span>\1</span></button>', inner, flags=re.S)
        inner = re.sub(r"<why>(.*?)</why>", r'</div><p class="why" hidden><b class="verdict"></b>\1</p>', inner, flags=re.S)
        return f'<div class="quiz" data-ans="{attrs(m[1])["ans"]}">{inner.strip()}</div>'

    src = re.sub(r"<step ([^>]*)>(.*?)</step>", step, src, flags=re.S)
    src = re.sub(r"<quiz ([^>]*)>(.*?)</quiz>", quiz, src, flags=re.S)
    src = re.sub(r"<sec ([^>]*)>", lambda m: '<section id="ov-{id}" data-nav="{nav}"><h3>{title}</h3>'.format(**attrs(m[1])), src)
    src = src.replace("</sec>", "</section>").replace("<arrow/>", ARROW)
    formulas = []

    def take(m):
        shown = m[1] is not None
        formulas.append((html.unescape(m[1] or m[2]), shown))
        return f"\x00{len(formulas) - 1}\x00"

    src = re.sub(r"\$\$(.+?)\$\$|\$([^$]+?)\$", take, src, flags=re.S)
    done = mathml(formulas)
    return re.sub("\x00(\\d+)\x00", lambda m: f'<div class="deq">{done[int(m[1])]}</div>' if formulas[int(m[1])][1] else done[int(m[1])], src)


def dialog(app, title, src):
    first, body = src.split("\n", 1)
    lesson, topic, sub = [p.strip() for p in first.removeprefix("<!--").removesuffix("-->").split("|")]
    return f"""<dialog class="ovw" id="ovw" data-app="{app}" aria-labelledby="ovwTitle">
  <header class="ovw-head">
    <div>
      <div class="eyebrow">Lesson overview · {lesson} · {topic}</div>
      <h2 class="ovw-title" id="ovwTitle">{title}</h2>
      <div class="ovw-sub">{sub}</div>
    </div>
    <button class="btn ovw-x" type="button" data-close title="Close the overview (Esc)" aria-label="Close">✕</button>
  </header>
  <div class="ovw-main">
    <nav class="ovw-nav" id="ovwNav" aria-label="Sections of the overview"></nav>
    <div class="ovw-body" id="ovwBody" tabindex="0">
{expand(body).strip()}
<section id="ov-terms" data-nav="Key terms"><h3>Key terms</h3><div id="ovwTerms"></div></section>
    </div>
  </div>
  <footer class="ovw-foot">
    <label title="Press O or the Lesson overview button to open it any time"><input type="checkbox" id="ovwShow"> Show this when the app opens</label>
    <a href="../guide/" target="_blank" rel="noopener">How to use these apps</a>
    <span class="spacer"></span>
    <button class="btn" type="button" id="ovwPrint" title="Print this overview, or save it as a PDF">Print</button>
    <button class="btn lo-go" type="button" data-close>Start exploring</button>
  </footer>
</dialog>"""


BUTTON = f'<button class="btn lesson" id="lessonBtn" type="button" title="What this lesson teaches, and steps to try in the app (O)">{ICON} Lesson overview</button>'
CUE = ('<div class="startcue" id="startCue" hidden><span class="lo-lbl" id="cueLbl"></span><div class="q" id="cueQ"></div>'
       '<button class="btn lo-go" type="button" id="cuePlay">▶ Play</button>'
       '<button class="linkbtn" type="button" id="cueOvw">Lesson overview</button></div>')


def put(page, name, text, anchor, after, kind="html"):
    """Replace the marked block, or add it beside the anchor the first time."""
    a, b = (f"/* <lesson:{name}> */", f"/* </lesson:{name}> */") if kind == "css" else (f"<!-- <lesson:{name}> -->", f"<!-- </lesson:{name}> -->")
    block = f"{a}\n{text.strip()}\n{b}"
    if a in page:
        i, j = page.index(a), page.index(b) + len(b)
        return page[:i] + block + page[j:]
    i = page.rindex(anchor) if name == "js" else page.index(anchor)
    i += len(anchor) if after else 0
    return page[:i] + ("\n" if after else "") + block + ("" if after else "\n") + page[i:]


def build(app):
    path = ROOT / app / "index.html"
    old = page = path.read_text(encoding="utf8")
    if "STIX+Two+Math" not in page:      # the math font the formulas need
        page = page.replace("&family=STIX+Two+Text", "&family=STIX+Two+Math&family=STIX+Two+Text", 1)
    title = re.search(r"<h1>(.*?)</h1>", page)[1]
    src = (HERE / "overviews" / f"{app}.html").read_text(encoding="utf8")
    page = put(page, "css", (HERE / "lesson.css").read_text(encoding="utf8"), "</style>", False, "css")
    page = put(page, "button", BUTTON, '<div class="top-actions">', True)
    page = put(page, "cue", CUE, '<div class="viewport" id="viewport">', True)
    page = put(page, "js", dialog(app, title, src) + "\n<script>\n" + (HERE / "lesson.js").read_text(encoding="utf8") + "</script>", "</body>", False)
    return path, old, page


def main():
    check, stale = "--check" in sys.argv, []
    apps = sorted(p.stem for p in (HERE / "overviews").glob("*.html"))
    for app in apps:
        path, old, new = build(app)
        if new != old:
            stale.append(app)
            if not check:
                path.write_text(new, encoding="utf8", newline="\n")
    print(f"{len(apps)} overviews; " + (("out of date: " if check else "updated: ") + ", ".join(stale) if stale else "every app is up to date."))
    sys.exit(1 if check and stale else 0)


if __name__ == "__main__":
    main()
