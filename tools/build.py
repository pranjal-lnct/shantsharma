#!/usr/bin/env python3
"""Builds the story library. Run from the repo folder:  python3 tools/build.py

Reads   stories/source/*.md
Writes  stories/<name>.html, hi/stories/<name>.html, stories/index.json, stories/text-en.json, stories/text-hi.json,
        and the plain list of stories inside work.html and hi/work.html
"""
import glob, hashlib, html, json, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = "https://pranjal-lnct.github.io/shantsharma/"
E = lambda s: html.escape(s, quote=True)
read = lambda f: open(f, encoding="utf-8").read()
def write(f, s):
    os.makedirs(os.path.dirname(f) or ".", exist_ok=True); open(f, "w", encoding="utf-8").write(s)
themes = json.loads(read("stories/themes.json"))
UI = {"en": dict(all="All stories", share="Share on WhatsApp", copy="Copy link", more="More stories", prev="Previous story", next="Next story", lib="Story library"),
      "hi": dict(all="सभी कहानियाँ", share="व्हाट्सऐप पर भेजें", copy="लिंक कॉपी करें", more="और कहानियाँ", prev="पिछली कहानी", next="अगली कहानी", lib="कहानी संग्रह")}

def parse(path):
    raw = read(path); m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    if not m: sys.exit(f"{path}: needs a details block between two --- lines")
    s = dict(re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*$", m[1], re.M)); s["id"] = os.path.basename(path)[:-3]
    parts = re.split(r"^## (English|Hindi)[ \t]*$", m[2], flags=re.M)
    s["text"] = {k: [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", v) if p.strip()] for k, v in zip(parts[1::2], parts[2::2])}
    for k in ("title", "place", "area", "year", "themes", "summary"):
        if not s.get(k): sys.exit(f"{path}: '{k}' is missing")
    if not re.fullmatch(r"[a-z0-9-]+", s["id"]): sys.exit(f"{path}: file name may hold only a-z, 0-9 and -")
    if not re.fullmatch(r"\d{4}", s["year"]): sys.exit(f"{path}: year must be four digits")
    s["themes"] = [t.strip() for t in s["themes"].split(",")]
    for t in s["themes"]:
        if t not in themes: sys.exit(f"{path}: theme '{t}' is not in stories/themes.json")
    if not s["text"].get("English"): sys.exit(f"{path}: '## English' text is missing")
    return s

S = sorted((parse(f) for f in glob.glob("stories/source/*.md")), key=lambda s: (int(s["year"]), s.get("order", "5"), s["id"]))
def F(s, k, L): return (s.get(k + "_hi") if L == "hi" else None) or s.get(k, "")
def body(s, L): return s["text"].get("Hindi") if L == "hi" and s["text"].get("Hindi") else s["text"]["English"]

write("stories/index.json", json.dumps([dict(id=s["id"], y=int(s["year"]), th=s["themes"], ph=s.get("photo", ""),
      **{L: [F(s, "title", L), F(s, "place", L), F(s, "area", L), F(s, "summary", L)] for L in ("en", "hi")}) for s in S], ensure_ascii=False, separators=(",", ":")))
for L in ("en", "hi"):
    write(f"stories/text-{L}.json", json.dumps({s["id"]: " ".join(body(s, L)) for s in S}, ensure_ascii=False, separators=(",", ":")))

def scene(name, L):
    src = read(("hi/" if L == "hi" else "") + "amarwara.html")
    m = re.search(rf'<div class="scene[^"]*" data-w="{name}".*?</div></div>(?=</div><div class="tell">)', src, re.S)
    if not m: sys.exit(f"scene '{name}' not found in amarwara.html")
    return m[0]

def related(s):
    score = lambda o: 3 * (o["area"] == s["area"]) + 2 * len(set(o["themes"]) & set(s["themes"])) - abs(int(o["year"]) - int(s["year"])) / 20
    return sorted((o for o in S if o is not s), key=score, reverse=True)[:3]

for L in ("en", "hi"):
    d, u = ("hi/" if L == "hi" else ""), UI[L]
    shell = read(d + "work.html")
    items = "".join(f'<li><a href="stories/{s["id"]}.html">{E(F(s,"title",L))}</a> <span>{E(F(s,"place",L))}, {s["year"]}</span></li>' for s in S)
    new = re.sub(r"<!--stories-->.*?<!--/stories-->", lambda m: f'<!--stories--><ul class="plain">{items}</ul><!--/stories-->', shell, flags=re.S)
    write(d + "work.html", new)
    head, tail = shell[:shell.index('<div class="open">')], shell[shell.index("</main>") + 7:]
    pre = lambda h: re.sub(r'((?:href|src)=")(?!https?:|#|mailto:)(?:\./(?="|#))?', r"\1../", h)
    head, tail = pre(head), pre(tail)
    head = re.sub(r'\n<link rel="alternate"[^>]*>', "", head)
    keep = set()
    for i, s in enumerate(S):
        t, pl, su = F(s, "title", L), F(s, "place", L), F(s, "summary", L); f = f'stories/{s["id"]}.html'; keep.add(d + f)
        img = f'{SITE}images/{s["photo"]}' if s.get("photo") else SITE + "images/shant-on-horseback.jpg"
        h = head.replace("<html ", '<html data-root="' + ("../../" if L == "hi" else "../") + '" ', 1)
        h = re.sub(r"<title>.*?</title>", lambda m: f"<title>{E(t)} | {'शांत कुमार शर्मा' if L=='hi' else 'Shant Kumar Sharma'}</title>", h)
        for a, b in (('name="description"', su), ('property="og:title"', t), ('property="og:description"', su), ('property="og:image"', img)):
            h = re.sub(rf'({a} content=")[^"]*', lambda m: m[1] + E(b), h)
        h = h.replace("</head>", f'<link rel="alternate" hreflang="en" href="{SITE}{f}">\n<link rel="alternate" hreflang="hi" href="{SITE}hi/{f}">\n</head>')
        en, hi = ("../../" + f, s["id"] + ".html") if L == "hi" else (s["id"] + ".html", "../hi/" + f)
        h = re.sub(r'(<a href=")[^"]*(" lang="en")', lambda m: m[1] + en + m[2], h); h = re.sub(r'(<a href=")[^"]*(" lang="hi")', lambda m: m[1] + hi + m[2], h)
        P = body(s, L); fallback = L == "hi" and not s["text"].get("Hindi")
        media = f'<div class="smedia">{scene(s["scene"], L)}</div>' if s.get("scene") else ""
        if s.get("photo"): media += f'<figure class="smedia"><img src="{"../../" if L=="hi" else "../"}images/{s["photo"]}" alt="{E(F(s,"photo_alt",L))}"><figcaption>{E(F(s,"photo_caption",L))}</figcaption></figure>'
        tags = "".join(f'<a href="../work.html?theme={x}#library">{E(themes[x][L])}</a>' for x in s["themes"])
        nav = "".join(f'<a href="{o["id"]}.html"><span>{lab}</span><b>{E(F(o,"title",L))}</b></a>' if o else "<span></span>" for o, lab in ((S[i-1] if i else None, u["prev"]), (S[i+1] if i + 1 < len(S) else None, u["next"])))
        rel = "".join(f'<a class="scard" href="{o["id"]}.html" data-id="{o["id"]}" data-area="{E(F(o,"area",L))}" data-year="{o["year"]}" data-theme="{o["themes"][-1]}"{" data-photo=" + chr(34) + o["photo"] + chr(34) if o.get("photo") else ""}><h3>{E(F(o,"title",L))}</h3><p>{E(F(o,"summary",L))}</p></a>' for o in related(s))
        write(d + f, h + f'''<main class="story-page"><article{' lang="en"' if fallback else ""}>
<header class="shead" data-id="{s["id"]}" data-theme="{s["themes"][-1]}"><div class="wrap"><a class="back" href="../work.html#library">{u["all"]}</a><h1 class="giant">{E(t)}</h1><p class="where">{E(pl)}, {s["year"]}</p></div></header>
<div class="wrap sbody">{media}<div class="stext">{"".join(f"<p>{E(p)}</p>" for p in P)}
<div class="tags">{tags}</div><div class="share"><a class="btn wa" href="https://wa.me/?text={E(__import__("urllib.parse").parse.quote(t + " " + SITE + d + f))}">{u["share"]}</a><button class="copy" type="button">{u["copy"]}</button></div></div></div></article>
<nav class="snav wrap" aria-label="{u["lib"]}">{nav}</nav>
{f'<section class="srel"><div class="wrap"><h2>{u["more"]}</h2><div class="sgrid">{rel}</div></div></section>' if rel else ""}</main>''' + tail)
    for f in glob.glob(d + "stories/*.html"):
        if f.replace(os.sep, "/") not in keep: os.remove(f)

v = hashlib.md5("".join(read(f) for f in ("style.css", "site.js", "water.js", "library.js", "content.js", "hi/content.js", "stories/index.json")).encode()).hexdigest()[:8]
for f in glob.glob("**/*.html", recursive=True):
    a = read(f); b = re.sub(r"\?v=[a-z0-9]+", "?v=" + v, a)
    if a != b: write(f, b)
print(len(S), "stories built")
