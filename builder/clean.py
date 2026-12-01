"""Turn Blogger post HTML (Word / Gemini / hand-styled pastes) into clean, semantic HTML."""
import re, html
from bs4 import BeautifulSoup, Comment, NavigableString, Tag

KEEP_ATTR = {"href", "src", "alt", "title", "id", "colspan", "rowspan", "open", "aria-hidden", "aria-label", "start", "type"}
KEEP_CSS = {
    "background", "background-color", "background-image", "border", "border-top", "border-bottom",
    "border-left", "border-right", "border-color", "border-width", "border-style", "border-radius",
    "padding", "padding-top", "padding-bottom", "padding-left", "padding-right",
    "margin", "margin-top", "margin-bottom", "display", "gap", "flex-wrap", "flex-direction",
    "align-items", "justify-content", "font-weight", "font-style", "letter-spacing", "color",
    "font-size", "text-align", "grid-template-columns", "list-style", "text-decoration",
}
DARK_LUM = 0.22

PS_KEYWORDS = r"if|else|elseif|foreach|for|while|do|until|switch|function|return|param|try|catch|finally|throw|in|begin|process|end|break|continue|filter|exit"
PS_OPS = r"eq|ne|gt|ge|lt|le|like|notlike|match|notmatch|contains|notcontains|in|notin|and|or|not|xor|is|isnot|replace|split|join|ceq|ieq|band|bor"
PS_RE = re.compile(
    r"(?P<com><#[\s\S]*?#>|#[^\n]*)"
    r"|(?P<str>@\"[\s\S]*?\"@|@'[\s\S]*?'@|\"(?:`.|[^\"`])*\"|'(?:''|[^'])*')"
    r"|(?P<var>\$\{[^}]+\}|\$[A-Za-z_][\w:]*|\$_|\$\$|\$\?)"
    r"|(?P<op>(?<![\w-])-(?:" + PS_OPS + r")\b)"
    r"|(?P<param>(?<![\w-])-[A-Za-z][\w]*)"
    r"|(?P<cmd>\b[A-Z][a-z]+-[A-Za-z0-9]+\b)"
    r"|(?P<kw>\b(?:" + PS_KEYWORDS + r")\b)"
    r"|(?P<num>\b\d+(?:\.\d+)?(?:KB|MB|GB|TB)?\b)",
    re.IGNORECASE,
)


def highlight_ps(code):
    out, pos = [], 0
    for m in PS_RE.finditer(code):
        kind = m.lastgroup
        if kind == "cmd" and not re.match(r"[A-Z][a-z]+-", m.group()):
            continue
        out.append(html.escape(code[pos:m.start()]))
        out.append(f'<span class="t-{kind}">{html.escape(m.group())}</span>')
        pos = m.end()
    out.append(html.escape(code[pos:]))
    return "".join(out)


def detect_lang(code):
    c = code.strip()
    if c.startswith("<") and c.rstrip().endswith(">"):
        return "xml"
    if re.search(r"\b[A-Z][a-z]+-[A-Z][A-Za-z]+\b", c) or "$" in c or re.search(r"^\s*#", c, re.M):
        return "powershell"
    return "text"


def lum(color):
    c = color.strip().lower()
    names = {"black": "#000000", "windowtext": "#000000", "white": "#ffffff"}
    c = names.get(c, c)
    m = re.match(r"#([0-9a-f]{3})$", c)
    if m:
        c = "#" + "".join(ch * 2 for ch in m.group(1))
    m = re.match(r"#([0-9a-f]{6})", c)
    if m:
        r, g, b = (int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))
    else:
        m = re.match(r"rgba?\(\s*(\d+)[,\s]+(\d+)[,\s]+(\d+)", c)
        if not m:
            return None
        r, g, b = (int(x) for x in m.groups())
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255


def clean_style(tag, style):
    decls = []
    for part in style.split(";"):
        if ":" not in part:
            continue
        k, v = part.split(":", 1)
        k, v = k.strip().lower(), v.strip()
        if k not in KEEP_CSS or not v:
            continue
        if k == "font-size" and not re.search(r"\d(px|rem|em|%)", v):
            continue
        if k == "text-align" and v.startswith("justify"):
            continue
        if k == "display" and tag.name in ("span", "p", "li") and v in ("inline", "block", "list-item"):
            continue
        if k in ("background", "background-color") and v.replace("!important", "").strip() in (
                "transparent", "white", "#fff", "#ffffff", "rgb(255, 255, 255)", "none", "initial", "inherit") \
                and tag.name in ("span", "p", "strong", "b", "em", "i", "code", "li", "a"):
            continue
        if k == "text-decoration" and "underline" in v and tag.name == "a":
            continue
        decls.append((k, v))
    has_bg = any(k.startswith("background") for k, _ in decls)
    if tag.name in ("table", "thead", "tbody", "tr", "td", "th"):
        decls = [(k, v) for k, v in decls if k in ("text-align", "font-weight")]
    elif tag.name in ("p", "h1", "h2", "h3", "h4", "h5", "li", "ul", "ol", "strong", "em", "span", "a", "code") and not has_bg:
        decls = [(k, v) for k, v in decls if not k.startswith(("margin", "padding", "border"))]
    final = []
    for k, v in decls:
        if k == "color":
            L = lum(v.replace("!important", ""))
            if L is not None and L < DARK_LUM and not has_bg:
                continue  # inherit the site's ink colour instead
            if tag.name == "a":
                continue
        final.append(f"{k}:{v}")
    return ";".join(final)


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:60] or "section"


def clean_post(raw_html, link_map):
    soup = BeautifulSoup(raw_html, "html.parser")
    keep_classes = soup.find("style") is not None

    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    for t in soup.find_all(["script", "button", "o:p", "meta", "link"]):
        t.decompose()
    for t in soup.find_all(class_=["buttons", "code-block-decoration"]):
        t.decompose()

    # Code blocks: one clean <pre><code> per block, highlighted at build time.
    for pre in soup.find_all("pre"):
        code_text = pre.get_text().replace(" ", " ").strip("\n")
        lang = detect_lang(code_text)
        body = highlight_ps(code_text) if lang == "powershell" else html.escape(code_text)
        new = BeautifulSoup(
            f'<div class="code"><div class="code-bar"><span>{ {"powershell": "PowerShell", "xml": "XML", "text": "Text"}[lang] }</span>'
            f'<button type="button" class="copy" aria-label="Copy code">Copy</button></div>'
            f'<pre><code class="lang-{lang}">{body}</code></pre></div>', "html.parser")
        wrapper = pre
        while wrapper.parent is not None and wrapper.parent.name in ("code-block", "div") and \
                len([c for c in wrapper.parent.children if isinstance(c, Tag)]) == 1:
            wrapper = wrapper.parent
        cb = pre.find_parent("code-block")
        if cb is not None:
            wrapper = cb
        wrapper.replace_with(new)

    # Inline code: plain text inside <code>
    for code in soup.find_all("code"):
        if code.find_parent("pre"):
            continue
        txt = code.get_text()
        code.clear()
        code.append(txt)

    for t in soup.find_all(["response-element", "code-block", "link-block", "font"]):
        t.unwrap()
    for t in soup.find_all("b"):
        t.name = "strong"
    for t in soup.find_all("i"):
        t.name = "em"

    for t in soup.find_all(True):
        if t.find_parent("div", class_="code") is not None or (t.name == "div" and "code" in (t.get("class") or [])):
            continue
        style = t.get("style", "")
        cls = t.get("class") if keep_classes else None
        for a in list(t.attrs):
            if a not in KEEP_ATTR:
                del t.attrs[a]
        if style:
            st = clean_style(t, style)
            if st:
                t["style"] = st
        if cls:
            cls = [c for c in cls if not c.startswith(("ng-", "Mso", "hljs"))]
            if cls:
                t["class"] = cls

    # Headings take the site colour unless they sit on a coloured panel
    for h in soup.find_all(["h1", "h2", "h3", "h4"]):
        st = h.get("style", "")
        if "color" in st and "background" not in st:
            on_panel = any("background" in (a.get("style") or "") for a in h.parents if isinstance(a, Tag))
            if not on_panel:
                st = ";".join(d for d in st.split(";") if not d.strip().startswith("color"))
                if st: h["style"] = st
                else: del h["style"]

    # Remove empty spans / unwrap attribute-less spans
    for sp in soup.find_all("span"):
        if not sp.attrs:
            sp.unwrap()
    for p in soup.find_all("p"):
        if not p.get_text(strip=True).replace(" ", "") and not p.find(["img", "br"]) and not p.attrs:
            p.decompose()

    # Links
    for a in soup.find_all("a"):
        href = a.get("href", "")
        for old, new in link_map.items():
            if href.split("?")[0].rstrip("/") == old.rstrip("/"):
                a["href"] = new
                break
        href = a.get("href", "")
        if href.startswith("http") and "hossainlabs" not in href:
            a["target"] = "_blank"
            a["rel"] = "noopener"

    for img in soup.find_all("img"):
        img["loading"] = "lazy"
        img["decoding"] = "async"
        if not img.get("alt"):
            img["alt"] = ""

    for table in soup.find_all("table"):
        if table.parent and table.parent.name == "div" and "table-wrap" in (table.parent.get("class") or []):
            continue
        wrap = soup.new_tag("div", attrs={"class": "table-wrap"})
        table.wrap(wrap)

    # Heading ids for the table of contents
    seen = set()
    toc = []
    for h in soup.find_all(["h2", "h3"]):
        text = " ".join(h.get_text(" ", strip=True).split())
        if not text:
            continue
        if not h.get("id"):
            base = slugify(text)
            hid, n = base, 2
            while hid in seen:
                hid, n = f"{base}-{n}", n + 1
            h["id"] = hid
        seen.add(h["id"])
        if h.name == "h2":
            toc.append((h["id"], text))

    # Description: first substantial paragraph
    desc = ""
    for p in soup.find_all(["p", "div"]):
        txt = " ".join(p.get_text(" ", strip=True).split())
        if len(txt) >= 80 and not p.find(["p", "div"]):
            desc = txt
            break
    words = len(soup.get_text(" ", strip=True).split())
    return str(soup), toc, desc, words
