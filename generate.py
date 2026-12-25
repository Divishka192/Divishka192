"""Draws assets/garden.svg: contributions bloom into flowers as an original princess walks by."""
import json, os, random, urllib.request

W, H, T = 900, 360, 16.0
BLOOM = [None, "#ffffff", "#ffc2d9", "#ff86b3", "#e0529c"]
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]

def contributions():
    token = os.getenv("GITHUB_TOKEN")
    if not token:  # preview only: made-up pattern
        random.seed(11)
        return [[random.choices(range(5), [38, 26, 19, 11, 6])[0] for _ in range(7)] for _ in range(53)], None
    q = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
      totalContributions weeks{contributionDays{contributionLevel}}}}}}"""
    req = urllib.request.Request("https://api.github.com/graphql",
        json.dumps({"query": q, "variables": {"u": os.environ["GH_USER"]}}).encode(),
        {"Authorization": f"bearer {token}"})
    cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [[LEVELS.index(d["contributionLevel"]) for d in w["contributionDays"]] for w in cal["weeks"]], cal["totalContributions"]

weeks, total = contributions()
garden = []
for i, week in enumerate(weeks):
    x = 111 + i * 13
    for j, lv in enumerate(week):
        y = 153 + j * 13
        if not lv:
            garden.append(f'<circle cx="{x}" cy="{y}" r="2" fill="#5f9e7a" opacity=".55"/>')
            continue
        petals = "".join(f'<ellipse cy="-3.4" rx="2.5" ry="3.4" transform="rotate({a})"/>' for a in range(0, 360, 72))
        delay = (x + 60) / 1020 * T
        garden.append(f'<g transform="translate({x} {y})"><g class="bloom" style="animation-delay:{delay:.2f}s" fill="{BLOOM[lv]}">{petals}<circle r="2" fill="#ffd45e"/></g></g>')

def typed(n, line):  # one of three lines, typed letter by letter
    return f'<text x="450" y="106" text-anchor="middle" font-size="18" class="line" style="animation-delay:{n*4}s">' + "".join(
        f'<tspan class="ch" style="animation-delay:{n*4 + k*.06:.2f}s">{c}</tspan>' for k, c in enumerate(line)) + "</text>"

lines = "".join(typed(n, s) for n, s in enumerate([
    "I build backends with Java and Spring Boot", "I teach machines to read sign language", "AWS and GitHub certified"]))
petals = "".join(f'<path class="fall" style="animation-delay:-{i*.9:.1f}s" d="M{(i*97)%900} -10q8 2 4 10q-9-2-4-10" fill="#ffb7d0"/>' for i in range(14))
flies = "".join(f'<g transform="translate({x} {y})"><g class="drift" style="animation-delay:-{d}s"><g class="wing" fill="{c}"><ellipse cx="-5" rx="5" ry="7"/><ellipse cx="5" rx="5" ry="7"/></g><path d="M0-6v12" stroke="#4a2a55" stroke-width="2"/></g></g>'
    for x, y, c, d in [(70, 130, "#ffd45e", 0), (820, 170, "#b99cff", 2), (760, 60, "#7fd6d0", 4)])
label = f"{total} contributions bloomed this year" if total is not None else "Preview with sample data"

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" role="img" aria-label="A princess walking through a garden grown from contributions">
<style>
text{{font-family:'Palatino Linotype',Palatino,Georgia,serif;fill:#4a2a55}}
.line{{opacity:0;animation:line 12s infinite}}
@keyframes line{{0%,31%{{opacity:1}}33%,100%{{opacity:0}}}}
.ch{{opacity:0;animation:ch 12s steps(1) infinite}}
@keyframes ch{{0%,33%{{opacity:1}}34%,100%{{opacity:0}}}}
.bloom{{animation:bloom {T}s ease-out infinite}}
@keyframes bloom{{0%{{transform:scale(.15)}}4%{{transform:scale(1.8) rotate(90deg)}}8%,92%{{transform:scale(1) rotate(72deg)}}100%{{transform:scale(.15)}}}}
.walk{{animation:walk {T}s linear infinite}}
@keyframes walk{{from{{transform:translateX(-60px)}}to{{transform:translateX(960px)}}}}
.sway{{animation:sway .8s ease-in-out infinite alternate}}
@keyframes sway{{from{{transform:rotate(-3deg)}}to{{transform:rotate(3deg)}}}}
.fall{{animation:fall 12s linear infinite}}
@keyframes fall{{to{{transform:translate(-70px,390px)}}}}
.drift{{animation:drift 6s ease-in-out infinite alternate}}
@keyframes drift{{to{{transform:translate(35px,-28px)}}}}
.wing{{animation:wing .25s ease-in-out infinite alternate}}
@keyframes wing{{to{{transform:scaleX(.25)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.walk{{transform:translateX(40px)}}.line:first-of-type,.line:first-of-type .ch{{opacity:1}}}}
</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#cdbdf5"/><stop offset=".6" stop-color="#ffd9e3"/><stop offset="1" stop-color="#ffe9c7"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#sky)"/>
<circle cx="450" cy="250" r="120" fill="#fff3d6" opacity=".7"/>
<path d="M0 260Q150 170 320 250T640 235T900 225V360H0Z" fill="#b9a4dc" opacity=".6"/>
<g fill="#9c86c8"><path d="M730 230v-55h14v-28l12-20 12 20v28h14v-45l13-24 13 24v100Z"/></g>
<path d="M0 290Q220 225 450 270T900 260V360H0Z" fill="#8cc7a1"/>
<path d="M0 325Q300 300 600 326T900 315V360H0Z" fill="#5f9e7a"/>
<text x="450" y="66" text-anchor="middle" font-size="42" font-style="italic">Divishka Bypilla</text>
{lines}{"".join(garden)}{flies}
<g class="walk"><g transform="translate(0 285)"><g class="sway">
 <path d="M-5-22Q-25-8-18 18Q-8 4 0-20Z" fill="#4a2a35"/>
 <path d="M-7-10H7Q10 18 28 46Q0 56-28 46Q-10 18-7-10Z" fill="#8e6fd8"/>
 <path d="M-3 0Q2 26-8 50Q4 52 14 49Q4 26 3 0Z" fill="#7fd6d0"/>
 <path d="M-8 0H8" stroke="#ffd45e" stroke-width="3"/>
 <path d="M5-7Q17 4 22-2" fill="none" stroke="#d99a78" stroke-width="4" stroke-linecap="round"/>
 <circle cy="-20" r="10" fill="#d99a78"/><path d="M-11-19Q-10-34 4-31Q13-28 10-20Q2-28-11-19Z" fill="#4a2a35"/>
 <circle cx="5" cy="-20" r="1.4" fill="#2a1830"/>
 <g fill="#ff86b3"><circle cx="-7" cy="-29" r="3.5"/><circle cx="0" cy="-32" r="4" fill="#fff"/><circle cx="7" cy="-29" r="3.5"/></g>
 <circle cx="24" cy="-4" r="5" fill="#ffd45e"/>
</g></g></g>
{petals}
<text x="450" y="347" text-anchor="middle" font-size="13" style="fill:#fff">{label}</text>
</svg>'''
os.makedirs("assets", exist_ok=True)
open("assets/garden.svg", "w").write(svg)
