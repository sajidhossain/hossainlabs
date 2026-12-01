"""Make a copy of dist/ with relative links so it can be browsed as a single-folder preview."""
import os, re, shutil
SRC = os.path.join(os.path.dirname(__file__), "..", "public")
OUT = os.path.join(os.path.dirname(__file__), "..", "preview")
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(SRC, OUT)
def rel(target, depth):
    path, _, frag = target.partition("#")
    if path.endswith("/") or path == "":
        path = path + "index.html"
    path = path.lstrip("/")
    return ("../" * depth) + path + (("#" + frag) if frag else "")
for root, _, files in os.walk(OUT):
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(root, f)
        depth = os.path.relpath(p, OUT).count(os.sep)
        h = open(p, encoding="utf-8").read()
        h = re.sub(r'(href|src)="(/[^"]*)"', lambda m: f'{m.group(1)}="{rel(m.group(2), depth)}"', h)
        h = h.replace('href="index.html#', 'href="#') if depth == 0 else h
        open(p, "w", encoding="utf-8").write(h)
print("preview ready")
