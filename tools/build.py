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
news = json.loads(read("stories/news.json"))
UI = {"en": dict(all="All stories", share="Share on WhatsApp", copy="Copy link", more="More stories", prev="Previous story", next="Next story", lib="Story library", glance="The story in brief", problem="The problem", action="What he did", change="What changed", mins="{} min read", drawn="Illustration", newsh="In the news", newsn="Published reports about these forests and the same problems, each with its own date. They are background, not reports about Shant Sharma’s own work.", read="Read it at {}"),
      "hi": dict(all="सभी कहानियाँ", share="व्हाट्सऐप पर भेजें", copy="लिंक कॉपी करें", more="और कहानियाँ", prev="पिछली कहानी", next="अगली कहानी", lib="कहानी संग्रह", glance="कहानी संक्षेप में", problem="समस्या", action="उन्होंने क्या किया", change="क्या बदला", mins="{} मिनट में पढ़ें", drawn="रेखाचित्र", newsh="समाचारों में", newsn="इन्हीं वनों और इन्हीं समस्याओं पर प्रकाशित रिपोर्टें, अपनी-अपनी तारीख के साथ। ये पृष्ठभूमि के लिए हैं, शांत शर्मा के अपने काम की रिपोर्टें नहीं।", read="{} पर पढ़ें")}

def parse(path):
    raw = read(path); m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    if not m: sys.exit(f"{path}: needs a details block between two --- lines")
    s = dict(re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*$", m[1], re.M)); s["id"] = os.path.basename(path)[:-3]
    parts = re.split(r"^## (English|Hindi)[ \t]*$", m[2], flags=re.M)
    s["text"] = {k: [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", v) if p.strip()] for k, v in zip(parts[1::2], parts[2::2])}
    for k in ("title", "place", "area", "themes", "summary"):
        if not s.get(k): sys.exit(f"{path}: '{k}' is missing")
    if not re.fullmatch(r"[a-z0-9-]+", s["id"]): sys.exit(f"{path}: file name may hold only a-z, 0-9 and -")
    s["year"] = s.get("year", "")
    if not re.fullmatch(r"(\d{4})?", s["year"]): sys.exit(f"{path}: year must be four digits, or left out if it is not known")
    s["news"] = [n.strip() for n in s.get("news", "").split(",") if n.strip()]
    for n in s["news"]:
        if n not in news: sys.exit(f"{path}: news '{n}' is not in stories/news.json")
    s["themes"] = [t.strip() for t in s["themes"].split(",")]
    for t in s["themes"]:
        if t not in themes: sys.exit(f"{path}: theme '{t}' is not in stories/themes.json")
    if not s["text"].get("English"): sys.exit(f"{path}: '## English' text is missing")
    return s

S = sorted((parse(f) for f in glob.glob("stories/source/*.md")), key=lambda s: (int(s["year"] or 9999), s.get("order", "5"), s["id"]))
def at(s, L): return F(s, "place", L) + (", " + s["year"] if s["year"] else "")
def pic(s): return s.get("photo") or (("art/" + s["art"]) if s.get("art") else "")
def F(s, k, L): return (s.get(k + "_hi") if L == "hi" else None) or s.get(k, "")
def body(s, L): return s["text"].get("Hindi") if L == "hi" and s["text"].get("Hindi") else s["text"]["English"]

write("stories/index.json", json.dumps([dict(id=s["id"], y=int(s["year"] or 0), th=s["themes"], ph=pic(s),
      **{L: [F(s, "title", L), F(s, "place", L), F(s, "area", L), F(s, "summary", L)] for L in ("en", "hi")}) for s in S], ensure_ascii=False, separators=(",", ":")))
for L in ("en", "hi"):
    write(f"stories/text-{L}.json", json.dumps({s["id"]: " ".join(re.sub(r"^(###|>|!!)\s*|\[(scene|photo)[^\]]*\]", "", p) for p in body(s, L)) for s in S}, ensure_ascii=False, separators=(",", ":")))

def scene(name, L):
    src = read(("hi/" if L == "hi" else "") + "amarwara.html")
    m = re.search(rf'<div class="scene[^"]*" data-w="{name}".*?</div></div>(?=</div><div class="tell">)', src, re.S)
    if not m: sys.exit(f"scene '{name}' not found in amarwara.html")
    return m[0]

def blocks(s, L):
    """Paragraphs, plus: ### heading   > standout line   !! title | background note   [scene]   [photo: file.webp | description | caption]"""
    out, first = [], True; root = "../../" if L == "hi" else "../"
    for p in body(s, L):
        if p.startswith("### "): out.append(f"<h2>{E(p[4:])}</h2>")
        elif p.startswith("> "): out.append(f'<p class="pull giant"><span>{E(p[2:])}</span></p>')
        elif p.startswith("!! "):
            t, _, x = p[3:].partition("|"); out.append(f"<aside><h2>{E(t.strip())}</h2><p>{E(x.strip())}</p></aside>")
        elif p == "[scene]" and s.get("scene"): out.append(f'<div class="wide">{scene(s["scene"], L)}</div>')
        elif p.startswith("[photo:"):
            f, a, c = ([q.strip() for q in p[7:-1].split("|")] + ["", ""])[:3]
            if not os.path.exists("images/" + f): sys.exit(f"{s['id']}: images/{f} not found")
            if f.startswith("ai/") and "AI" not in c: sys.exit(f"{s['id']}: the caption of images/{f} must say it is AI-generated")
            out.append(f'<figure class="wide"><img src="{root}images/{f}" alt="{E(a)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>')
        else: out.append(f'<p{" class=" + chr(34) + "lead" + chr(34) if first else ""}>{E(p)}</p>'); first = False
    return "\n".join(out)

def related(s):
    score = lambda o: 3 * (o["area"] == s["area"]) + 2 * len(set(o["themes"]) & set(s["themes"])) - (abs(int(o["year"]) - int(s["year"])) / 20 if o["year"] and s["year"] else 0)
    return sorted((o for o in S if o is not s), key=score, reverse=True)[:3]

for L in ("en", "hi"):
    d, u = ("hi/" if L == "hi" else ""), UI[L]
    shell = read(d + "work.html")
    items = "".join(f'<li><a href="stories/{s["id"]}.html">{E(F(s,"title",L))}</a> <span>{E(at(s,L))}</span></li>' for s in S)
    new = re.sub(r"<!--stories-->.*?<!--/stories-->", lambda m: f'<!--stories--><ul class="plain">{items}</ul><!--/stories-->', shell, flags=re.S)
    write(d + "work.html", new)
    head, tail = shell[:shell.index('<div class="open">')], shell[shell.index("</main>") + 7:]
    pre = lambda h: re.sub(r'((?:href|src)=")(?!https?:|#|mailto:)(?:\./(?="|#))?', r"\1../", h)
    head, tail = pre(head), pre(tail)
    head = re.sub(r'\n<link rel="alternate"[^>]*>', "", head)
    keep = set()
    for i, s in enumerate(S):
        t, pl, su = F(s, "title", L), F(s, "place", L), F(s, "summary", L); f = f'stories/{s["id"]}.html'; keep.add(d + f)
        img = f'{SITE}images/{pic(s)}' if pic(s) else SITE + "images/shant-on-horseback.jpg"
        h = head.replace("<html ", '<html data-root="' + ("../../" if L == "hi" else "../") + '" ', 1)
        h = re.sub(r"<title>.*?</title>", lambda m: f"<title>{E(t)} | {'शांत कुमार शर्मा' if L=='hi' else 'Shant Kumar Sharma'}</title>", h)
        for a, b in (('name="description"', su), ('property="og:title"', t), ('property="og:description"', su), ('property="og:image"', img)):
            h = re.sub(rf'({a} content=")[^"]*', lambda m: m[1] + E(b), h)
        h = h.replace("</head>", f'<link rel="alternate" hreflang="en" href="{SITE}{f}">\n<link rel="alternate" hreflang="hi" href="{SITE}hi/{f}">\n</head>')
        en, hi = ("../../" + f, s["id"] + ".html") if L == "hi" else (s["id"] + ".html", "../hi/" + f)
        h = re.sub(r'(<a href=")[^"]*(" lang="en")', lambda m: m[1] + en + m[2], h); h = re.sub(r'(<a href=")[^"]*(" lang="hi")', lambda m: m[1] + hi + m[2], h)
        fallback = L == "hi" and not s["text"].get("Hindi")
        media = f'<figure class="wide"><img src="{"../../" if L=="hi" else "../"}images/{s["photo"]}" alt="{E(F(s,"photo_alt",L))}"><figcaption>{E(F(s,"photo_caption",L))}</figcaption></figure>' if s.get("photo") else ""
        if s.get("art") and not os.path.exists("images/art/" + s["art"]): sys.exit(f"{s['id']}: images/art/{s['art']} not found")
        art = f'<img src="{"../../" if L=="hi" else "../"}images/art/{s["art"]}" alt="{E(F(s,"art_alt",L))}" fetchpriority="high"><p class="drawn">{u["drawn"]}</p>' if s.get("art") else ""
        facts = "".join(f"<div><h2>{u[k]}</h2><p>{E(F(s,k,L))}</p></div>" for k in ("problem", "action", "change") if s.get(k))
        if facts: facts = f'<section class="facts" aria-label="{u["glance"]}"><div class="wrap">{facts}</div></section>'
        mins = u["mins"].format(max(1, round(len(" ".join(body(s, L)).split()) / 190)))
        reports = "".join(f'<li><p class="when">{E(n["date"][L])}</p><div><h3>{E(n["title"][L])}</h3><p>{E(n["text"][L])}</p><a href="{E(n["url"])}" target="_blank" rel="noopener">{u["read"].format(E(n["source"]))}</a></div></li>' for n in (news[k] for k in s["news"]))
        if reports: reports = f'<section class="reports" id="news"><h2>{u["newsh"]}</h2><p>{u["newsn"]}</p><ol>{reports}</ol></section>'
        tags = "".join(f'<a href="../work.html?theme={x}#library">{E(themes[x][L])}</a>' for x in s["themes"])
        nav = "".join(f'<a href="{o["id"]}.html"><span>{lab}</span><b>{E(F(o,"title",L))}</b></a>' if o else "<span></span>" for o, lab in ((S[i-1] if i else None, u["prev"]), (S[i+1] if i + 1 < len(S) else None, u["next"])))
        rel = "".join(f'<a class="scard" href="{o["id"]}.html" data-id="{o["id"]}" data-area="{E(F(o,"area",L))}" data-year="{o["year"]}" data-theme="{o["themes"][-1]}"{" data-photo=" + chr(34) + pic(o) + chr(34) if pic(o) else ""}><h3>{E(F(o,"title",L))}</h3><p>{E(F(o,"summary",L))}</p></a>' for o in related(s))
        write(d + f, h + f'''<main class="story-page"><article{' lang="en"' if fallback else ""}>
<header class="shead{" pictured" if s.get("art") else ""}" data-id="{s["id"]}" data-theme="{s["themes"][-1]}">{art}<div class="wrap"><a class="back" href="../work.html#library">{u["all"]}</a><h1 class="giant">{E(t)}</h1><p class="where">{E(at(s,L))} <span>{mins}</span></p></div></header>
{facts}<div class="longread" style="--c:{themes[s["themes"][-1]]["colour"]}">{media}{blocks(s, L)}
{reports}<div class="send"><div class="tags">{tags}</div><div class="share"><a class="btn wa" href="https://wa.me/?text={E(__import__("urllib.parse").parse.quote(t + " " + SITE + d + f))}">{u["share"]}</a><button class="copy" type="button">{u["copy"]}</button></div></div></div></article>
<nav class="snav wrap" aria-label="{u["lib"]}">{nav}</nav>
{f'<section class="srel"><div class="wrap"><h2>{u["more"]}</h2><div class="sgrid">{rel}</div></div></section>' if rel else ""}</main>''' + tail)
    for f in glob.glob(d + "stories/*.html"):
        if f.replace(os.sep, "/") not in keep: os.remove(f)

v = hashlib.md5("".join(read(f) for f in ("style.css", "site.js", "water.js", "library.js", "content.js", "hi/content.js", "stories/index.json")).encode()).hexdigest()[:8]
for f in glob.glob("**/*.html", recursive=True):
    a = read(f); b = re.sub(r"\?v=[a-z0-9]+", "?v=" + v, a)
    if a != b: write(f, b)
print(len(S), "stories built")
