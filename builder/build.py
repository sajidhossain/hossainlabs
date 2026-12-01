"""Build the Hossain Labs static site into ./dist from the Blogger export."""
import json, os, shutil, html, re, sys
from datetime import datetime
from email.utils import format_datetime
sys.path.insert(0, os.path.dirname(__file__))
from content import *          # noqa
from clean import clean_post

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "data", "hossainlabs-content.json")
OUT = os.path.join(ROOT, "..", "public")
OLD = "https://hossainlabs.blogspot.com"
E = html.escape


def fmt_date(d):
    return f"{d.day} {d.strftime('%B %Y')}"


# ---------- load posts ----------
data = json.load(open(SRC, encoding="utf-8"))
link_map = {}
for old, slug in SLUGS.items():
    link_map[OLD + old] = f"/blog/{slug}/"
link_map[OLD + "/p/portfolio.html"] = "/#work"
link_map[OLD + "/"] = "/"

posts = []
for p in data["posts"]:
    url = next(l["href"] for l in p["link"] if l["rel"] == "alternate")
    old = url.replace(OLD, "")
    if old not in SLUGS:
        raise SystemExit(f"No slug for {old}")
    body, toc, desc, words = clean_post(p["content"]["$t"], link_map)
    pub = datetime.fromisoformat(p["published"]["$t"])
    upd = datetime.fromisoformat(p["updated"]["$t"])
    if len(desc) > 158:
        desc = desc[:155].rsplit(" ", 1)[0].rstrip(",.;:") + "…"
    labels = [c["term"] for c in p.get("category", [])]
    order = [k for k in TOPICS]
    labels.sort(key=order.index)
    posts.append(dict(title=p["title"]["$t"].strip(), old=old, slug=SLUGS[old], url=f"/blog/{SLUGS[old]}/",
                      body=body, toc=toc, desc=desc, minutes=max(1, round(words / 220)), pub=pub, upd=upd, labels=labels))
posts.sort(key=lambda x: x["pub"], reverse=True)
by_old = {p["old"]: p for p in posts}
assert len(set(p["slug"] for p in posts)) == len(posts)


# ---------- shared layout ----------
LOGO = ('<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><rect x="1" y="1" width="28" height="28" rx="8" fill="#0b7a75"/>'
        '<path d="M9 8v14M21 8v14M9 15h12" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M22 4.5h6.5v6.5z" fill="#d6345b"/></svg>')

NAV = [("/#work", "Work"), ("/#expertise", "Expertise"), ("/#services", "Services"), ("/#experience", "Experience"), ("/blog/", "Blog")]


def page(title, desc, path, body, *, og_type="website", extra_head="", current=""):
    canonical = SITE_URL + path
    nav = "".join(f'<a href="{h}"{" aria-current=page" if current == t else ""}>{t}</a>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1c2f">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{SITE_NAME}" href="/feed.xml">
<link rel="preload" href="/assets/fonts/schibsted-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/">{LOGO}<span>{SITE_NAME}</span></a>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Main">{nav}<a class="cta" href="/#contact">Contact</a></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <p style="margin:0">© {datetime.now().year} {PERSON} · {SITE_NAME}</p>
    <nav aria-label="Footer">
      <a href="/blog/">Blog</a><a href="/feed.xml">RSS</a>
      <a href="{CONTACT['linkedin']}" rel="noopener">LinkedIn</a>
      <a href="{CONTACT['upwork']}" rel="noopener">Upwork</a>
      <a href="mailto:{CONTACT['email']}">Email</a>
    </nav>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def topic_chip(label):
    slug, name, _ = TOPICS[label]
    return f'<a href="/topics/{slug}/">{E(name)}</a>'


def card(p, kicker=None, title=None):
    return (f'<a class="post-card" href="{p["url"]}"><span class="chip c-teal">{E(kicker or TOPICS[p["labels"][0]][1])}</span>'
            f'<h3>{E(title or p["title"])}</h3><p>{E(p["desc"])}</p><span class="more">Read article</span></a>')


# ---------- hero drawing ----------
HERO_ART = """<svg class="art" viewBox="0 0 520 470" role="img" aria-labelledby="art-t art-d">
<title id="art-t">A labelled document inside three access boundaries</title>
<desc id="art-d">An AI request travels toward a document marked Confidential. It passes an identity check in Entra ID, a device check in Intune and a data check in Microsoft Purview.</desc>
<defs>
 <linearGradient id="g-doc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe8ef"/></linearGradient>
 <linearGradient id="g-in" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b3550"/><stop offset="1" stop-color="#12263c"/></linearGradient>
 <filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#030a14" flood-opacity=".55"/></filter>
</defs>
<rect x="30" y="86" width="460" height="364" rx="40" fill="rgba(255,255,255,.025)" stroke="#5fb3ae" stroke-opacity=".55" stroke-width="1.5"/>
<rect x="84" y="142" width="352" height="262" rx="32" fill="rgba(255,255,255,.035)" stroke="#8fb0d6" stroke-opacity=".6" stroke-width="1.5"/>
<rect x="138" y="198" width="244" height="162" rx="24" fill="url(#g-in)" stroke="#f0a1b4" stroke-opacity=".75" stroke-width="1.5"/>
<path class="trace" d="M418 66 C 400 120, 360 150, 330 200 S 300 250, 292 262" fill="none" stroke="#9fd3cf" stroke-width="2.5" stroke-linecap="round"/>
<g fill="#0e1c2f" stroke-width="2.5"><circle cx="398" cy="104" r="7" stroke="#5fb3ae"/><circle cx="357" cy="154" r="7" stroke="#8fb0d6"/><circle cx="326" cy="207" r="7" stroke="#f0a1b4"/></g>
<g stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M395 104l2.4 2.4 4-4.6" stroke="#5fb3ae"/><path d="M354 154l2.4 2.4 4-4.6" stroke="#8fb0d6"/><path d="M323 207l2.4 2.4 4-4.6" stroke="#f0a1b4"/></g>
<g font-family="Schibsted Grotesk, system-ui, sans-serif">
 <g transform="translate(54 70)"><rect width="150" height="34" rx="9" fill="#0e1c2f" stroke="#5fb3ae"/><text x="14" y="22" fill="#fff" font-size="14" font-weight="700">Entra ID</text><text x="80" y="22" fill="#9fd3cf" font-size="13">identity</text></g>
 <g transform="translate(108 126)"><rect width="140" height="34" rx="9" fill="#0e1c2f" stroke="#8fb0d6"/><text x="14" y="22" fill="#fff" font-size="14" font-weight="700">Intune</text><text x="70" y="22" fill="#bcd0e8" font-size="13">device</text></g>
 <g transform="translate(160 182)"><rect width="132" height="34" rx="9" fill="#0e1c2f" stroke="#f0a1b4"/><text x="14" y="22" fill="#fff" font-size="14" font-weight="700">Purview</text><text x="84" y="22" fill="#f7c3cf" font-size="13">data</text></g>
 <g filter="url(#sh)">
  <path d="M206 226h76l22 22v96a8 8 0 0 1-8 8h-90a8 8 0 0 1-8-8v-110a8 8 0 0 1 8-8z" fill="url(#g-doc)"/>
  <path d="M282 226v16a6 6 0 0 0 6 6h16" fill="#c9d6e2"/>
 </g>
 <g fill="#b7c6d4"><rect x="214" y="256" width="54" height="7" rx="3.5" fill="#0e1c2f"/><rect x="214" y="274" width="74" height="5" rx="2.5"/><rect x="214" y="286" width="66" height="5" rx="2.5"/><rect x="214" y="298" width="76" height="5" rx="2.5"/><rect x="214" y="310" width="48" height="5" rx="2.5"/></g>
 <g class="tag"><g transform="rotate(-6 300 283)"><rect x="244" y="318" width="118" height="30" rx="7" fill="#d6345b"/><circle cx="258" cy="333" r="4" fill="#fff"/><text x="268" y="338" fill="#fff" font-size="14" font-weight="800">Confidential</text></g></g>
 <g transform="translate(300 14)" filter="url(#sh)"><rect width="212" height="52" rx="14" fill="#ffffff"/><path d="M110 52l8 10 8-10z" fill="#ffffff"/><text x="16" y="22" fill="#566272" font-size="12" font-weight="600">Ask AI</text><text x="16" y="40" fill="#0e1c2f" font-size="14" font-weight="700">Summarise Project Obsidian</text></g>
</g>
</svg>"""

CHECK = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="8" fill="#0b7a75"/><path d="M4.6 8.2l2.2 2.2 4.6-4.8" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'


# ---------- home ----------
def build_home():
    chip_cls = ["c-red", "c-blue", "c-teal"]
    work = "".join(
        f'<article class="case"><div class="area"><span class="chip {chip_cls[i]}">{E(a)}</span></div>'
        f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div></article>' for i, (a, t, d) in enumerate(WORK))
    exp = ""
    for area, prod, items, proof in EXPERTISE:
        dl = "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in items)
        pr = f'<p class="proof">{CHECK}<span>{E(proof)}</span></p>' if proof else ""
        exp += f'<section class="area-block"><p class="prod">{E(prod)}</p><h3>{E(area)}</h3><dl>{dl}</dl>{pr}</section>'
    feat = "".join(card(by_old[o], k, t) for o, k, t in FEATURED)
    quotes = "".join(f"<blockquote><p style='margin:0'>“{E(q)}”</p><cite>Upwork client, Microsoft 365 admin support</cite></blockquote>" for q in REVIEWS)
    svcs = ""
    for name, intro, items, links in SERVICES:
        li = "".join(f"<li><strong>{E(k)}</strong><span>{E(v)}</span></li>" for k, v in items)
        ln = "".join(f'<a class="btn {"solid" if i == 0 else "ghost"}" href="{h}"{" rel=noopener" if h.startswith("http") else ""}>{E(t)}</a>' for i, (t, h) in enumerate(links))
        svcs += f'<article class="svc"><h3>{E(name)}</h3><p>{E(intro)}</p><ul>{li}</ul><div class="links">{ln}</div></article>'
    tl = "".join(f'<li><div class="when">{E(w)}</div><div class="what"><h3>{E(c)}</h3><p class="role">{E(r)}</p><p>{E(d)}</p></div></li>' for c, r, w, d in EXPERIENCE)
    certs = "".join(f'<div><h3>{E(g)}</h3><ul>' + "".join(f'<li><span class="code-tag">{c}</span><span>{E(n)}</span></li>' for c, n in items) + "</ul></div>" for g, items in CERTS)
    net = "".join(f"<p><strong style='color:var(--ink)'>{E(n)}</strong><br>{E(d)}</p>" for n, d in NETWORKING)
    stats = "".join(f"<div><dt>{a}</dt><dd>{E(b)}</dd></div>" for a, b in STATS)
    latest = "".join(card(p) for p in posts[:3])

    person_ld = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": PERSON, "jobTitle": TITLE,
        "url": SITE_URL + "/", "address": {"@type": "PostalAddress", "addressLocality": "Dhaka", "addressCountry": "BD"},
        "sameAs": [CONTACT["linkedin"], CONTACT["upwork"]],
        "knowsAbout": ["Microsoft Purview", "Microsoft Entra ID", "Exchange Online", "Microsoft Intune", "Microsoft 365 Copilot", "PowerShell"],
        "alumniOf": "Khulna University"})

    body = f"""
<section class="hero">
  <div class="wrap">
    <div>
      <p class="who"><span class="dot" aria-hidden="true"></span><span>Open to new projects</span><span style="opacity:.75">{PERSON}, Dhaka</span></p>
      <h1>Modern Workplace &amp; Data Security Engineer</h1>
      <p class="intro">I help teams see where sensitive data lives, who can access it, and what needs to change before they roll out Microsoft 365 Copilot. My work brings together Microsoft Purview, Entra ID, and Exchange.</p>
      <div class="actions"><a class="btn solid" href="#work">Explore my work</a><a class="btn ghost" href="/blog/">Read the blog</a></div>
    </div>
    <figure>{HERO_ART}<figcaption>Copilot answers from whatever a user can already open. I check identity, device, and data controls before it goes live.</figcaption></figure>
  </div>
  <div class="wrap stats-wrap"><dl class="stats">{stats}</dl></div>
</section>

<section class="band" id="work">
  <div class="wrap">
    <h2 class="section">Selected work</h2>
    <p class="lede">{E(ABOUT)}</p>
    <div class="work">{work}</div>
  </div>
</section>

<section class="band wash" id="expertise">
  <div class="wrap">
    <h2 class="section">Technical expertise</h2>
    <p class="lede">Eight areas I work in every week, from data protection and identity to the servers and networks underneath.</p>
    <div class="grid2">{exp}</div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="head-row"><h2 class="section">Featured from the blog</h2><a class="btn ghost" href="/blog/" style="color:var(--ink)">Browse all {len(posts)} articles</a></div>
    <div class="cards">{feat}</div>
    <h3 style="font-size:20px;margin:44px 0 18px">Latest articles</h3>
    <div class="cards">{latest}</div>
  </div>
</section>

<section class="band wash">
  <div class="wrap reviews">
    <div><h2 class="section">What clients say</h2><div class="score">5.0</div><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><p style="color:var(--muted);margin:8px 0 18px">Average across 4 client reviews on Upwork</p><a href="{CONTACT['upwork']}" rel="noopener">View on Upwork</a></div>
    <div class="quotes">{quotes}</div>
  </div>
</section>

<section class="band" id="services">
  <div class="wrap">
    <h2 class="section">Consulting services</h2>
    <p class="lede">Every engagement starts with a review of what you already have. Changes are piloted and documented before they are enforced.</p>
    <div class="services">{svcs}</div>
  </div>
</section>

<section class="band wash" id="experience">
  <div class="wrap">
    <h2 class="section">Professional experience</h2>
    <p class="lede">From on-premises infrastructure to escalated Microsoft 365 support and security consulting.</p>
    <ol class="timeline">{tl}</ol>
  </div>
</section>

<section class="band" id="certifications">
  <div class="wrap">
    <h2 class="section">Microsoft certifications</h2>
    <p class="lede">Ten Microsoft certifications across administration, identity, data security, security operations, and AI.</p>
    <div class="certs">{certs}</div>
    <div class="extra">
      <div><h3>Networking credentials</h3>{net}</div>
      <div><h3>Education</h3><p><strong style="color:var(--ink)">B.Sc. in Electronics and Communication Engineering</strong><br>Khulna University, 2016</p></div>
      <div><h3>Working languages</h3><p>English and Bengali</p></div>
    </div>
  </div>
</section>

<section class="band contact" id="contact">
  <div class="wrap">
    <div>
      <h2>Work with me</h2>
      <p>Get in touch about engineering roles, consulting, or Microsoft 365 training.</p>
      <a class="mail" href="mailto:{CONTACT['email']}">{CONTACT['email']}</a>
    </div>
    <ul>
      <li><a href="mailto:{CONTACT['email']}">Email me <small>Roles, projects, training</small></a></li>
      <li><a href="{CONTACT['whatsapp']}" rel="noopener">Chat on WhatsApp <small>+880 1705 353581</small></a></li>
      <li><a href="{CONTACT['linkedin']}" rel="noopener">Connect on LinkedIn <small>sajid-hossain</small></a></li>
      <li><a href="{CONTACT['upwork']}" rel="noopener">View Upwork work history <small>5.0 rating</small></a></li>
    </ul>
  </div>
</section>"""
    title = f"{PERSON} | {TITLE} | {SITE_NAME}"
    desc = "Md Sajid Hossain helps teams protect sensitive data with Microsoft Purview, Entra ID and Exchange, and get Microsoft 365 ready for Copilot."
    write("index.html", page(title, desc, "/", body, extra_head=f'<script type="application/ld+json">{person_ld}</script>'))


# ---------- blog index and topic pages ----------
def topic_counts():
    c = {k: 0 for k in TOPICS}
    for p in posts:
        for l in p["labels"]:
            c[l] += 1
    return c


def post_rows(items):
    rows = ""
    for p in items:
        text = E((p["title"] + " " + p["desc"] + " " + " ".join(p["labels"])).lower())
        topics = "|".join(TOPICS[l][0] for l in p["labels"])
        rows += (f'<li data-topics="{topics}" data-text="{text}"><a class="row" href="{p["url"]}"><h2>{E(p["title"])}</h2>'
                 f'<p>{E(p["desc"])}</p><span class="meta"><span class="chip c-teal">{E(TOPICS[p["labels"][0]][1])}</span>'
                 f'<span>{p["minutes"]} min read</span></span></a></li>')
    return rows


SEARCH_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'


def build_blog():
    counts = topic_counts()
    btns = f'<button type="button" data-topic="" aria-pressed="true">All <span class="n">{len(posts)}</span></button>' + "".join(
        f'<button type="button" data-topic="{s}" aria-pressed="false">{E(n)} <span class="n">{counts[k]}</span></button>'
        for k, (s, n, _) in TOPICS.items() if counts[k])
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Blog</p>
  <h1>Hossain Labs blog</h1>
  <p>{E(TAGLINE)}</p>
</div></section>
<section class="band" style="padding-top:40px"><div class="wrap">
  <div class="tools"><label class="search"><span class="skip">Search articles</span>{SEARCH_ICON}<input id="q" type="search" placeholder="Search articles, for example DLP or Set-CalendarProcessing" autocomplete="off"></label><strong id="count" aria-live="polite"></strong></div>
  <div class="filters" role="group" aria-label="Filter by topic">{btns}</div>
  <ul class="list" id="posts">{post_rows(posts)}</ul>
  <p class="empty" id="empty" hidden>No articles match that search. Try a product name such as Purview, Exchange or Intune, or choose All.</p>
</div></section>"""
    write("blog/index.html", page(f"Blog: Microsoft 365, Purview, Entra ID and PowerShell guides | {SITE_NAME}",
                                  "Practical Microsoft 365 admin guides from real support cases: Purview, Copilot readiness, Entra ID, Exchange Online, Intune and PowerShell.",
                                  "/blog/", body, current="Blog"))

    for label, (slug, name, blurb) in TOPICS.items():
        items = [p for p in posts if label in p["labels"]]
        if not items:
            continue
        links = "".join(f'<a href="/topics/{s}/"{" aria-current=page" if s == slug else ""}>{E(n)} <span class="n">{counts[k]}</span></a>'
                        for k, (s, n, _) in TOPICS.items() if counts[k])
        body = f"""
<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a> / {E(name)}</p>
  <h1>{E(name)}</h1>
  <p>{E(blurb)}</p>
</div></section>
<section class="band" style="padding-top:40px"><div class="wrap">
  <nav class="filters" aria-label="Topics"><a href="/blog/">All topics</a>{links}</nav>
  <ul class="list">{post_rows(items)}</ul>
</div></section>"""
        write(f"topics/{slug}/index.html", page(f"{name} articles | {SITE_NAME}", f"{blurb} {len(items)} articles by {PERSON}.",
                                                f"/topics/{slug}/", body, current="Blog"))


# ---------- posts ----------
def build_posts():
    for i, p in enumerate(posts):
        newer = posts[i - 1] if i > 0 else None
        older = posts[i + 1] if i + 1 < len(posts) else None
        toc = ""
        if len(p["toc"]) >= 3:
            toc = '<aside class="toc" aria-label="On this page"><p>On this page</p><ol>' + "".join(
                f'<li><a href="#{hid}">{E(t)}</a></li>' for hid, t in p["toc"]) + "</ol></aside>"
        related = [q for q in posts if q is not p and set(q["labels"]) & set(p["labels"])]
        related.sort(key=lambda q: (-len(set(q["labels"]) & set(p["labels"])), -q["pub"].timestamp()))
        rel = "".join(card(q) for q in related[:3])
        pager = '<nav class="pager" aria-label="More articles">'
        if older:
            pager += f'<a href="{older["url"]}"><small>Previous article</small>{E(older["title"])}</a>'
        if newer:
            pager += f'<a class="next" href="{newer["url"]}"><small>Next article</small>{E(newer["title"])}</a>'
        pager += "</nav>"
        chips = "".join(topic_chip(l) for l in p["labels"])
        updated = ""
        if (p["upd"] - p["pub"]).days >= 30:
            updated = f'<span>Updated {fmt_date(p["upd"])}</span>'
        ld = json.dumps({
            "@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
            "datePublished": p["pub"].isoformat(), "dateModified": p["upd"].isoformat(),
            "author": {"@type": "Person", "name": PERSON, "url": SITE_URL + "/"},
            "publisher": {"@type": "Person", "name": PERSON},
            "mainEntityOfPage": SITE_URL + p["url"], "keywords": ", ".join(p["labels"]),
            "image": SITE_URL + "/assets/og.png"})
        body = f"""
<article>
<header class="article-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a> / <a href="/topics/{TOPICS[p['labels'][0]][0]}/">{E(TOPICS[p['labels'][0]][1])}</a></p>
  <div class="chips">{chips}</div>
  <h1>{E(p['title'])}</h1>
  <div class="meta"><span>By {PERSON}</span><span>{fmt_date(p['pub'])}</span>{updated}<span>{p['minutes']} min read</span></div>
</div></header>
<div class="wrap layout{'' if toc else ' solo'}">
  <div>
    <div class="prose">{p['body']}</div>
    <section class="author" aria-label="About the author"><div class="avatar" aria-hidden="true">SH</div>
      <div><h2>{PERSON}</h2><p>{E(TITLE)} in Dhaka. Microsoft 365, Purview, Entra ID and Exchange, from real tenants and support cases.</p>
      <a href="/#contact">Work with me</a> · <a href="{CONTACT['linkedin']}" rel="noopener">LinkedIn</a></div></section>
    {pager}
  </div>
  {toc}
</div>
</article>
<section class="band related"><div class="wrap"><h2 class="section" style="font-size:30px">Related articles</h2><div class="cards">{rel}</div></div></section>"""
        title = p["title"] if len(p["title"]) <= 62 else p["title"]
        write(f"blog/{p['slug']}/index.html",
              page(f"{title} | {SITE_NAME}", p["desc"], p["url"], body, og_type="article",
                   extra_head=f'<meta property="article:published_time" content="{p["pub"].isoformat()}">'
                              f'<script type="application/ld+json">{ld}</script>', current="Blog"))


# ---------- extras ----------
def build_extras():
    write("404.html", page(f"Page not found | {SITE_NAME}", "This page does not exist.", "/404.html", """
<section class="band notfound"><div class="wrap"><h1>This page has moved or does not exist</h1>
<p class="lede" style="margin:0 auto 26px">Articles now live at short addresses under /blog/. Search the blog to find what you were looking for.</p>
<a class="btn solid" href="/blog/">Go to the blog</a></div></section>"""))
    urls = ["/", "/blog/"] + [f"/topics/{s}/" for k, (s, _, _) in TOPICS.items() if topic_counts()[k]] + [p["url"] for p in posts]
    lastmod = {p["url"]: p["upd"].date().isoformat() for p in posts}
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE_URL}{u}</loc>" + (f"<lastmod>{lastmod[u]}</lastmod>" if u in lastmod else "") + "</url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    items = "".join(f"""  <item><title>{E(p['title'])}</title><link>{SITE_URL}{p['url']}</link><guid>{SITE_URL}{p['url']}</guid>
    <pubDate>{format_datetime(p['pub'])}</pubDate><description>{E(p['desc'])}</description></item>\n""" for p in posts)
    write("feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>{SITE_NAME}</title><link>{SITE_URL}/</link><description>{E(TAGLINE)}</description><language>en</language>
{items}</channel></rss>
""")
    # Cloudflare Pages redirects (old Blogger-style paths, in case they are requested on the new host)
    red = "/p/portfolio.html /#work 301\n" + "".join(f"{p['old']} {p['url']} 301\n" for p in posts)
    red += "/search/label/* /blog/ 301\n"
    write("_redirects", red)
    # Redirect map for the old Blogger site
    mp = {p["old"]: p["url"] for p in posts}
    mp["/p/portfolio.html"] = "/#work"
    labels = {"/search/label/" + k.replace(" ", "%20").replace("&", "%26"): f"/topics/{v[0]}/" for k, v in TOPICS.items()}
    mp.update(labels)
    snippet = f"""<!-- Only after the new site is live: paste this right after <head> in Blogger, Theme > Customize (arrow) > Edit HTML, then Save. -->
<script>
//<![CDATA[
(function () {{
  var NEW = '{SITE_URL}';
  var map = {json.dumps(mp, indent=2)};
  var path = location.pathname;
  var target = map[path] || map[decodeURIComponent(path)];
  if (!target) {{ target = path.indexOf('/search') === 0 ? '/blog/' : '/'; }}
  location.replace(NEW + target + location.hash);
}})();
//]]>
</script>
"""
    write("../data/blogger-redirect-snippet.html", snippet)
    json.dump({p["old"]: SITE_URL + p["url"] for p in posts}, open(os.path.join(OUT, "..", "data", "url-map.json"), "w"), indent=2)


def write(rel, text):
    path = os.path.normpath(os.path.join(OUT, rel))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    build_home(); build_blog(); build_posts(); build_extras()
    print(f"Built {len(posts)} posts into {os.path.abspath(OUT)}")
