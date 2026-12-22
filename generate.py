"""Draws the animated profile cards into assets/ and writes README.md."""
import json, os, datetime as dt, urllib.request, io, textwrap
from html import escape
from pathlib import Path

USER = "yasin-coded"
NAME = "Yasin"
ROLE = "Full Stack Web Developer"
PLACE = "Mirpur, Dhaka, Bangladesh"
# Repo names to show, in order. Leave empty for your 4 latest pushed repos.
PROJECTS = []
# Fill in your links. Empty ones are hidden. Gmail format: "mailto:you@gmail.com"
WEBSITE = "https://yasinnn.vercel.app"
SOCIALS = {"LinkedIn": "https://www.linkedin.com/in/yasin-bin-ahsan-sium/", "Gmail": "mailto:ybasiam360@gmail.com"}

# Write your story between the triple quotes. Leave a blank line between paragraphs.
# Leave it empty to hide the card.
STORY = """
Hi, I'm **Yasin Bin Ahsan (Sium)**, a Full-Stack Web Developer based in Dhaka, Bangladesh.

I specialize in building web applications using **Python, Django, Django REST Framework, React, and PostgreSQL**. With a background in graphic design and STEM, I enjoy combining technical problem-solving with creative thinking to build functional, intuitive, and visually engaging digital experiences.

I'm passionate about continuous learning, exploring emerging technologies, and turning ideas into reality through code.
"""

BG, LINE, TEXT, DIM = "#0b120c", "#1d2b1f", "#e6f4e6", "#8aa38d"
G = ["#132317", "#0f4429", "#006d32", "#26a641", "#39d353"]
ROOT = Path(__file__).parent

# 1. DATA ------------------------------------------------------------
QUERY = """query($u:String!){user(login:$u){name avatarUrl
 contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}
 repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,orderBy:{field:PUSHED_AT,direction:DESC}){
  totalCount nodes{name description url stargazerCount primaryLanguage{name color}
   languages(first:10){edges{size node{name}}}}}}}"""

def fetch():
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}"})
    res = json.load(urllib.request.urlopen(req))
    if "errors" in res:
        raise SystemExit(res["errors"])
    return res["data"]["user"]

def streaks(days):
    best = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        best = max(best, run)
    cur = 0
    tail = days if days[-1]["contributionCount"] else days[:-1]  # today may still be empty
    for d in reversed(tail):
        if not d["contributionCount"]:
            break
        cur += 1
    return cur, best

# 2. DRAWING HELPERS --------------------------------------------------
CSS = """text{font-family:ui-monospace,Consolas,monospace}
@keyframes pop{from{opacity:0;transform:scale(0)}to{opacity:1;transform:scale(1)}}
@keyframes glow{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes hop{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
.f{animation:fade .6s steps(6) both}
.p{transform-box:fill-box;transform-origin:center;animation:pop .4s steps(4) both}
.g{animation:glow 2.4s steps(6) infinite}
.h{animation:hop 1.6s steps(4) infinite}"""

def svg(name, w, h, body):
    (ROOT / "assets" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<style>{CSS}</style><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="{BG}" stroke="{LINE}"/>'
        f'{body}</svg>', encoding="utf-8")

def t(x, y, s, size=12, fill=TEXT, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>'

def sq(x, y, s, fill, delay=None, cls="p"):
    a = "" if delay is None else f' class="{cls}" style="animation-delay:{delay:.2f}s"'
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="2" fill="{fill}"{a}/>'

def title(text, sub):
    dots = "".join(sq(18 + i % 3 * 6, 18 + i // 3 * 6, 5, G[1 + i % 4], i * .2, "g") for i in range(6))
    return dots + t(44, 29, text, 15, extra='font-weight="bold"') + t(56 + len(text) * 9, 29, sub, 11, DIM)

# 5x7 pixel font for the big name (A-Z, a-z and _)
FONT = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", """
01110 10001 10001 11111 10001 10001 10001|11110 10001 11110 10001 10001 10001 11110|01111 10000 10000 10000 10000 10000 01111|11110 10001 10001 10001 10001 10001 11110|11111 10000 11110 10000 10000 10000 11111|11111 10000 11110 10000 10000 10000 10000|01111 10000 10000 10111 10001 10001 01111|10001 10001 11111 10001 10001 10001 10001|11111 00100 00100 00100 00100 00100 11111|00111 00010 00010 00010 00010 10010 01100|10001 10010 10100 11000 10100 10010 10001|10000 10000 10000 10000 10000 10000 11111|10001 11011 10101 10101 10001 10001 10001|10001 11001 10101 10011 10001 10001 10001|01110 10001 10001 10001 10001 10001 01110|11110 10001 10001 11110 10000 10000 10000|01110 10001 10001 10001 10101 10010 01101|11110 10001 10001 11110 10100 10010 10001|01111 10000 10000 01110 00001 00001 11110|11111 00100 00100 00100 00100 00100 00100|10001 10001 10001 10001 10001 10001 01110|10001 10001 10001 10001 10001 01010 00100|10001 10001 10001 10101 10101 11011 10001|10001 10001 01010 00100 01010 10001 10001|10001 10001 01010 00100 00100 00100 00100|11111 00001 00010 00100 01000 10000 11111
""".strip().split("|")))

FONT["_"] = "00000 " * 6 + "11111"

# lowercase letters; g j p q y have two extra rows for their tails
FONT.update(line.split(":") for line in """
a:00000 00000 01110 00001 01111 10001 01111
b:10000 10000 11110 10001 10001 10001 11110
c:00000 00000 01110 10000 10000 10001 01110
d:00001 00001 01111 10001 10001 10001 01111
e:00000 00000 01110 10001 11111 10000 01110
f:00110 01001 01000 11100 01000 01000 01000
g:00000 00000 01111 10001 10001 10001 01111 00001 01110
h:10000 10000 11110 10001 10001 10001 10001
i:00100 00000 01100 00100 00100 00100 01110
j:00010 00000 00110 00010 00010 00010 00010 10010 01100
k:10000 10000 10010 10100 11000 10100 10010
l:01100 00100 00100 00100 00100 00100 01110
m:00000 00000 11010 10101 10101 10101 10101
n:00000 00000 11110 10001 10001 10001 10001
o:00000 00000 01110 10001 10001 10001 01110
p:00000 00000 11110 10001 10001 10001 11110 10000 10000
q:00000 00000 01111 10001 10001 10001 01111 00001 00001
r:00000 00000 10110 11001 10000 10000 10000
s:00000 00000 01111 10000 01110 00001 11110
t:01000 01000 11100 01000 01000 01001 00110
u:00000 00000 10001 10001 10001 10011 01101
v:00000 00000 10001 10001 10001 01010 00100
w:00000 00000 10001 10001 10101 10101 01010
x:00000 00000 10001 01010 00100 01010 10001
y:00000 00000 10001 10001 10001 10001 01111 00001 01110
z:00000 00000 11111 00010 00100 01000 11111
""".split("\n") if line)

def avatar(url):
    """Turns your avatar into 24x24 green pixels."""
    try:
        from PIL import Image
        img = Image.open(io.BytesIO(urllib.request.urlopen(url).read())).convert("L").resize((24, 24))
        return "".join(sq(22 + x * 7, 22 + y * 7, 6, G[min(4, img.getpixel((x, y)) * 5 // 256)], (x + y) * .03)
                       for y in range(24) for x in range(24))
    except Exception as e:
        print("avatar skipped:", e)
        return ""

# 3. CARDS ------------------------------------------------------------
def header(user):
    b = avatar(user["avatarUrl"])
    b += t(228, 45, f"~/{USER} $ whoami", 12, DIM)
    name = (user["name"] or NAME).strip()[:9]
    s = min(7, 560 // (len(name) * 6))
    for i, ch in enumerate(name):
        for y, row in enumerate(FONT.get(ch, "00000 " * 7).split()):
            for x, bit in enumerate(row):
                if bit == "1":
                    col = i * 6 + x
                    b += sq(228 + col * s, 62 + y * s, s - 2, G[4], col * .04)
    b += f'<rect class="g" x="{228 + len(name)*6*s}" y="{62+6*s}" width="{s*3}" height="{s-2}" fill="{G[4]}"/>'
    b += t(228, 156, ROLE, 20, extra='font-weight="bold"') + t(228, 178, PLACE, 13, DIM) + t(228, 200, "@" + USER, 12, G[3])
    svg("header", 800, 212, b)

def story():
    lines = []
    for para in STORY.strip().split("\n\n"):
        lines += textwrap.wrap(" ".join(para.split()), 90) + [""]
    lines.pop()
    b = title("My Story", "cat story.txt")
    for i, line in enumerate(lines):
        b += t(24, 60 + i * 20, line, 13, extra=f'class="f" style="animation-delay:{i*.25:.2f}s"')
    svg("story", 800, 60 + len(lines) * 20, b)

def about(rows):
    b = title("About", "git log --graph") + t(24, 62, "$ git log --graph --oneline --decorate", 11, DIM)
    b += f'<rect x="33" y="82" width="2" height="60" fill="{G[2]}"/>'
    for i, (h, msg) in enumerate(rows):
        y = 78 + i * 30
        b += f'<g class="p" style="animation-delay:{i*.5}s">' + sq(29, y, 10, G[4 - i]) + t(52, y + 9, h, 11, G[3]) + t(120, y + 9, msg) + "</g>"
    svg("about", 800, 168, b)

def stats(values):
    b = title("Stats", "last 12 months")
    for i, (label, v) in enumerate(values):
        x = 26 + i * 74
        n = min(10, v.bit_length() + (v > 0))  # log scale
        for k in range(n * 3):
            b += sq(x + k % 3 * 11, 180 - k // 3 * 11, 9, G[3 if n > 5 else 2], k * .05)
        b += t(x + 16, 180 - max(n, 1) * 11 + 4, v, 13, extra='text-anchor="middle"')
        b += t(x + 16, 210, label, 11, DIM, 'text-anchor="middle"')
    svg("stats", 395, 230, b)

def languages(repos):
    total = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            total[e["node"]["name"]] = total.get(e["node"]["name"], 0) + e["size"]
    top = sorted(total.items(), key=lambda kv: -kv[1])[:4]
    whole = sum(v for _, v in top) or 1
    pct = [(n, round(v * 100 / whole)) for n, v in top]
    cells = [G[4 - i] for i, (_, p) in enumerate(pct) for _ in range(p)][:100]
    b = title("Languages", "by code size")
    b += "".join(sq(22 + i % 10 * 16, 50 + i // 10 * 16, 13, c, i * .02) for i, c in enumerate(cells))
    for i, (n, p) in enumerate(pct):
        b += sq(206, 58 + i * 26, 10, G[4 - i]) + t(224, 67 + i * 26, n) + t(370, 67 + i * 26, f"{p}%", extra='text-anchor="end"')
    svg("languages", 395, 230, b)

def contributions(cal, cur, best):
    weeks = cal["weeks"]
    level = dict(zip(["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"], G))
    b = title("Contributions", "last 12 months")
    month = None
    for x, w in enumerate(weeks):
        first = dt.date.fromisoformat(w["contributionDays"][0]["date"])
        if first.month != month and first.day <= 7:
            b += t(24 + x * 11, 56, first.strftime("%b"), 9, DIM)
            month = first.month
        for d in w["contributionDays"]:
            y = (dt.date.fromisoformat(d["date"]).weekday() + 1) % 7
            b += sq(24 + x * 11, 64 + y * 11, 9, level[d["contributionLevel"]], x * .03 + y * .03)
    for i, (label, val) in enumerate([("Total", cal["totalContributions"]), ("Current streak", f"{cur} days"), ("Longest streak", f"{best} days")]):
        b += t(635, 52 + i * 42, label, 10, DIM) + t(635, 72 + i * 42, val, 18, G[4] if i == 2 else TEXT, 'font-weight="bold"')
    svg("contributions", 800, 172, b)

def project(i, r):
    lang = r["primaryLanguage"] or {"name": "-", "color": DIM}
    name = r["name"] if len(r["name"]) <= 34 else r["name"][:33] + "…"
    desc = r["description"] or ""
    desc = desc if len(desc) <= 52 else desc[:51] + "…"
    b = "".join(sq(352 + k % 3 * 8, 18 + k // 3 * 8, 6, G[1 + k % 4], k * .25, "g") for k in range(9))
    b += t(20, 34, name, 14, extra='font-weight="bold"') + t(20, 74, desc, 11)
    b += f'<circle cx="25" cy="112" r="5" fill="{lang["color"]}"/>' + t(36, 116, lang["name"], 11, DIM) + t(374, 116, f'★ {r["stargazerCount"]}', 11, DIM, 'text-anchor="end"')
    svg(f"project{i}", 395, 135, b)

def stack():
    icons = json.loads((ROOT / "icons.json").read_text(encoding="utf-8"))
    b = title("Stack", "tools I can use")
    for i, ic in enumerate(icons):
        x, y = 30 + i % 6 * 128, 52 + i // 6 * 82
        b += (f'<g class="h" style="animation-delay:{i*.15:.2f}s"><g transform="translate({x+32},{y}) scale(1.7)">'
              f'<path fill="{G[4]}" d="{ic["path"]}"/></g></g>') + t(x + 52, y + 62, ic["name"], 11, DIM, 'text-anchor="middle"')
    svg("stack", 800, 222, b)

def social(name):
    b = sq(14, 14, 10, G[4], 0, "g") + t(34, 24, name, 13)
    svg(f"social-{name.lower()}", 120, 38, b)

# 4. BUILD ------------------------------------------------------------
def website():
    label = WEBSITE.split("//")[-1].strip("/")
    w = 52 + len(label) * 8
    svg("website", w, 38, sq(14, 14, 10, G[4], 0, "g") + t(34, 24, label + " ↗", 13))
    return f'<a href="{WEBSITE}"><img src="assets/website.svg" width="{w}" alt="My website"></a>'

def img(name, width, url=None):
    tag = f'<img src="assets/{name}.svg" width="{width}" alt="{name}">'
    return f'<a href="{url}">{tag}</a>' if url else tag

def build(user):
    (ROOT / "assets").mkdir(exist_ok=True)
    c = user["contributionsCollection"]
    cal = c["contributionCalendar"]
    repos = [r for r in user["repositories"]["nodes"] if r["name"].lower() != USER.lower()]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    cur, best = streaks(days)
    langs = list(dict.fromkeys(r["primaryLanguage"]["name"] for r in repos if r["primaryLanguage"]))[:3]

    header(user)
    about([("HEAD", "Writing " + ", ".join(langs)),
           ("stats", f"{cal['totalContributions']} contributions in the last year"),
           ("streak", f"Longest streak: {best} days")])
    stats([("Commits", c["totalCommitContributions"]), ("PRs", c["totalPullRequestContributions"]),
           ("Issues", c["totalIssueContributions"]), ("Stars", sum(r["stargazerCount"] for r in repos)),
           ("Repos", user["repositories"]["totalCount"])])
    languages(repos)
    contributions(cal, cur, best)
    stack()
    if STORY.strip():
        story()
    by_name = {r["name"].lower(): r for r in repos}
    picked = [by_name[n.lower()] for n in PROJECTS if n.lower() in by_name]
    cards = []
    for i, r in enumerate(picked or repos[:4]):
        project(i, r)
        cards.append(img(f"project{i}", "49%", r["url"]))
    links = []
    for name, url in SOCIALS.items():
        if url:
            social(name)
            links.append(img(f"social-{name.lower()}", "120", url))

    parts = [img("header", "100%"), website(), img("story", "100%") if STORY.strip() else "", img("about", "100%"), img("stats", "49%") + "\n" + img("languages", "49%"),
             img("contributions", "100%"), "\n".join(cards), img("stack", "100%"), " ".join(links)]
    (ROOT / "README.md").write_text("".join(f'<p align="center">\n{p}\n</p>\n\n' for p in parts if p), encoding="utf-8")

if __name__ == "__main__":
    build(fetch())