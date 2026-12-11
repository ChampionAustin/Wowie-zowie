"""
Builds "The World That Was: Thessaloniki (Salonika)" virtual museum.
Run:       python3 build_museum.py   ->   creates museum.html
Then in Google Sites: Insert > Embed > "Embed code" > paste everything in museum.html.

Edit CURATOR_NAME and CURATOR_PARAGRAPH below before you build.
"""
from html import escape

CURATOR_NAME = "Austin Abenhaim"
AI_USED = "Claude (made by Anthropic)"
# The drawn postcard of Salonika on the outside page. Set to True to show it again.
SHOW_OUTSIDE_DRAWING = False
CURATOR_PARAGRAPH = (
    "To build this museum, I gave Claude my finished research packet and the rubric, and I asked it "
    "to turn my research into a virtual museum using my exact words. I wanted it to have an Outside, "
    "a Lobby with doors, a room for every section, and pictures that actually connect to Thessaloniki. "
    "After that I had to ask it to change a few things. I asked it to fix the code, add my name as the "
    "curator, take out a drawing of Salonika that it made, and check my museum against the rubric. "
    "I also had it add some hidden secrets for visitors to find, like songs, a dreidel, and a bonus game. "
    "The hardest part was getting it to work. When I first copied the code into a PDF, the lines got cut "
    "in half and the whole thing broke, so Claude had to put the code back together. Then when I put it "
    "into Google Sites, it only showed a beige screen or plain text, and the Enter button did nothing, "
    "because I was copying the words on the page instead of the actual code. Claude and GitHub are also "
    "blocked on my school Chromebook, so I had to get the code from my phone to my Chromebook another way. "
    "In the end I learned that AI can build a lot really fast, but I still had to check everything, "
    "fix problems, and make sure my own research was what showed up in the museum."
)

# ---------------------------------------------------------------------------
# Research packet content (exact words, not changed)
# ---------------------------------------------------------------------------
ROOMS = [
    {
        "id": "room1", "num": "Room 1", "title": "Before The War",
        "tag": "Build a real picture of your city's Jewish community before the war.",
        "art": "synagogue",
        "items": [
            ("Population",
             "I am using the year 1935. The Jewish population of Thessaloniki at the time was 60,000.",
             "https://jewishvirtuallibrary.org/salonika-greece-virtual-jewish-history-tour"),
            ("A Synagogue",
             "One synagogue in Thessaloniki was Sicilia Yashan. I know it was named after Sicily because many Italian migrants from Sicily lived there.",
             "https://jewishvirtuallibrary.org/salonika-greece-virtual-jewish-history-tour"),
            ("A Community Leader",
             "One community leader was Rabbi Zvi Koretz. He was appointed the Chief Rabbi of Salonika in 1933.",
             "https://www.jewishvirtuallibrary.org/koretz-zvi"),
            ("Language",
             "In Thessaloniki, they spoke Judeo-Spanish (Ladino). This came from Spain.",
             "https://www.jewishlanguages.org/judeo-spanish-judezmo-ladino"),
            ("A Jewish Neighborhood",
             "There was a quarter in Thessaloniki named Baron de Hirsch. What stood out about the city was that people were actually concentrated there.",
             "https://encyclopedia.ushmm.org/content/en/article/salonika"),
        ],
        "reflect": ("Critical Thinking: A Civilization, Not a Number",
            "A place whose story stuck out to me was the Talmud Torah Hagadol, a massive school founded in Thessaloniki in 1520 that employed 200 teachers and educated over 10000 kids. Beyond academics, it had a library for everyone, a printing press, a treasury, a fabric industry, and a congregation. This stood out to me because it shows Thessaloniki was not just a collection of statistics, but an organized, thriving society."),
    },
    {
        "id": "room2", "num": "Room 2", "title": "The Chanukah Question",
        "tag": "What did this community absorb, and what did it never give up?",
        "art": "scale",
        "items": [
            ("What They Absorbed",
             "One thing that the Jewish community in Thessaloniki absorbed from the people around them was their way of speaking. This means their vocabulary was incorporated into Ladino, and their expressions were much more similar to those of Greeks, Turks, and Balkan people than to Jews from other parts of the world.",
             "https://www.jewishlanguages.org/judeo-spanish-judezmo-ladino"),
            ("What They Never Gave Up",
             "Despite living in the Ottoman Empire and Greece for over four centuries after being expelled from Spain in 1492, the community refused to give up their Judeo-Spanish language and their strict observance of Shabbat.",
             "https://www.jewishlanguages.org/judeo-spanish-judezmo-ladino"),
            ("Why?",
             "They likely absorbed the local words into Ladino because doing business, trading at the port, and talking with their neighbors required a shared vocabulary for daily life. However, keeping Ladino as their core language and observing Shabbat were essential to preserving Sephardic heritage and Jewish identity so they wouldn't lose who they were.",
             None),
        ],
        "reflect": None,
    },
    {
        "id": "room3", "num": "Room 3", "title": "Pirsumei HaMitzvah",
        "tag": "How visible was Jewish life in daily public life — not just behind closed doors?",
        "art": "port",
        "items": [
            ("Jewish Life in Public",
             "Jewish life was so visible in Thessaloniki that its busy commercial port had basically shut down on Shabbat and on Jewish holidays, and the community operated 59 synagogues across the city.",
             "https://aish.com/jewish-history-of-thessaloniki-salonika/"),
        ],
        "reflect": ("Critical Thinking: Easy to See, or Private?",
            "Based on the 59 synagogues across the city and the fact that the entire port was closed on Shabbat and Yom Tov, Thessaloniki’s Jewish life was very easy to see and shaped the public rhythm of the whole city. Rather than practicing Judaism privately, the community lived openly and visibly as a major part of Thessaloniki’s daily life and economy."),
    },
    {
        "id": "room4", "num": "Room 4", "title": "The War",
        "tag": "What happened to this community during WWII?",
        "art": "candle", "dark": True,
        "items": [
            ("1941 – 1943",
             "Thessaloniki’s WWII story took place between 1941 and 1943, starting when Nazi Germany invaded and occupied the city in April 1941. During the occupation, the Germans forced Jewish men into hard labor, destroyed the historic Jewish cemetery, and deported almost the entire community to Nazi camps in 1943.",
             "https://encyclopedia.ushmm.org/content/en/article/salonika"),
            ("July 11, 1942",
             "On July 11, 1942, a day known as Black Sabbath, 9000 Jewish men were ordered to assemble in Liberty Square in Salonika, where they were humiliated and terrorized by the Nazis before being sent into forced labor.",
             "https://www.yadvashem.org/holocaust/this-month/july/1942.html"),
            ("Jack Kakis",
             "Jack Kakis was a Jewish man from Salonika who escaped from a Nazi forced labor camp and joined the underground resistance movement in Athens, where he bombed factories and wrote anti-German slogans on the city streets at night before joining partisan fighters in the mountains.",
             "https://encyclopedia.ushmm.org/content/en/article/salonika"),
        ],
        "reflect": None,
    },
    {
        "id": "room5", "num": "Room 5", "title": "Honoring Their Memory",
        "tag": "How does the community today honor those who died and those who survived the Shoah?",
        "art": "museum",
        "items": [
            ("Honoring Their Memory",
             "Today, Thessaloniki is honoring the victims and survivors by constructing Greece's Holocaust museum, supported by a $1 million donation from Pfizer CEO Albert Bourla. He donated because his parents were survivors of the Holocaust and they were from Thessaloniki.",
             "https://www.genesisprize.org/press-center/2024-10-29-genesis-prize-founder-stan-polovets-to-attend-ceremony-with-presidents-of-germany-and-greece"),
            ("When, Where, and Why It Matters",
             "The foundation stone of the Holocaust Museum of Greece was laid in Thessaloniki in October 2024, "
             "at a ceremony attended by the presidents of Germany and Greece. The museum is being built near the "
             "city's old railway station, the place where the Jews of Thessaloniki were put on trains to the Nazi "
             "camps in 1943. It is important because almost the entire Jewish community of Thessaloniki was murdered, "
             "and the museum makes sure people remember who they were and teaches future generations what happened.",
             "https://www.genesisprize.org/press-center/2024-10-29-genesis-prize-founder-stan-polovets-to-attend-ceremony-with-presidents-of-germany-and-greece"),
        ],
        "reflect": None,
    },
]

APPROVED = [
    ("USHMM: Salonika", "https://encyclopedia.ushmm.org/content/en/article/salonika"),
    ("Jewish Virtual Library: Salonika", "https://jewishvirtuallibrary.org/salonika-greece-virtual-jewish-history-tour"),
    ("Jewish Language Project: Judeo-Spanish (Ladino)", "https://www.jewishlanguages.org/judeo-spanish-judezmo-ladino"),
    ("Jewish Virtual Library: Zvi Koretz", "https://www.jewishvirtuallibrary.org/koretz-zvi"),
    ("Yad Vashem: This Month — July 1942", "https://www.yadvashem.org/holocaust/this-month/july/1942.html"),
    ("Aish: Jewish History of Thessaloniki", "https://aish.com/jewish-history-of-thessaloniki-salonika/"),
    ("Genesis Prize: Holocaust Museum of Greece", "https://www.genesisprize.org/press-center/2024-10-29-genesis-prize-founder-stan-polovets-to-attend-ceremony-with-presidents-of-germany-and-greece"),
]

# ---------------------------------------------------------------------------
# Hand-drawn SVG art connected to Thessaloniki
# ---------------------------------------------------------------------------
WAVES = '<path d="M0 0 Q25 -8 50 0 T100 0 T150 0 T200 0 T250 0 T300 0 T350 0 T400 0" fill="none" stroke-width="3"/>'

WHITE_TOWER = """
<svg viewBox="0 0 400 260" class="hero-art" aria-label="The White Tower on the Thessaloniki waterfront">
  <circle cx="300" cy="70" r="34" fill="#f2c14e" opacity=".9"/>
  <rect x="0" y="200" width="400" height="60" fill="#1d4e89"/>
  <g stroke="#9cc7f0" transform="translate(0,215)">""" + WAVES + """</g>
  <g stroke="#9cc7f0" transform="translate(-25,235)">""" + WAVES + """</g>
  <!-- White Tower -->
  <rect x="160" y="70" width="80" height="130" fill="#f7f3ea" stroke="#c9bfa8"/>
  <rect x="152" y="62" width="96" height="12" fill="#efe8d8" stroke="#c9bfa8"/>
  <g fill="#efe8d8" stroke="#c9bfa8">
    <rect x="152" y="52" width="10" height="10"/><rect x="170" y="52" width="10" height="10"/>
    <rect x="188" y="52" width="10" height="10"/><rect x="206" y="52" width="10" height="10"/>
    <rect x="224" y="52" width="10" height="10"/><rect x="238" y="52" width="10" height="10"/>
  </g>
  <rect x="180" y="30" width="40" height="24" fill="#f7f3ea" stroke="#c9bfa8"/>
  <g fill="#3b4a5a"><rect x="195" y="90" width="10" height="18" rx="5"/><rect x="175" y="125" width="8" height="15" rx="4"/>
  <rect x="217" y="125" width="8" height="15" rx="4"/><rect x="195" y="155" width="10" height="18" rx="5"/></g>
  <!-- ship -->
  <g transform="translate(40,180)"><path d="M0 18 L60 18 L52 30 L8 30 Z" fill="#7a4b2a"/>
  <line x1="30" y1="18" x2="30" y2="-20" stroke="#7a4b2a" stroke-width="2"/>
  <path d="M30 -18 L52 10 L30 10 Z" fill="#f7f3ea"/></g>
  <!-- distant hills -->
  <path d="M250 200 Q300 165 350 185 T400 175 L400 200 Z" fill="#6c8a6a" opacity=".7"/>
</svg>"""

ART = {
"synagogue": """<svg viewBox="0 0 200 140" class="room-art"><rect x="40" y="50" width="120" height="80" fill="#f7f3ea" stroke="#b08d57" stroke-width="2"/>
<path d="M30 52 L100 15 L170 52 Z" fill="#b08d57"/>
<g fill="#1d4e89"><path d="M60 130 V95 a12 12 0 0 1 24 0 V130 Z"/><path d="M116 130 V95 a12 12 0 0 1 24 0 V130 Z"/></g>
<path d="M100 26 l7 12 h-14 z M100 42 l7 -12 h-14 z" fill="none" stroke="#f7f3ea" stroke-width="2"/>
<rect x="92" y="62" width="16" height="22" rx="8" fill="#f2c14e"/></svg>""",
"scale": """<svg viewBox="0 0 200 140" class="room-art"><line x1="100" y1="20" x2="100" y2="125" stroke="#b08d57" stroke-width="4"/>
<rect x="70" y="122" width="60" height="8" fill="#b08d57"/><line x1="40" y1="40" x2="160" y2="40" stroke="#b08d57" stroke-width="4"/>
<path d="M40 40 L20 80 H60 Z" fill="none" stroke="#1d4e89" stroke-width="2"/> <path d="M160 40 L140 80 H180 Z" fill="none" stroke="#1d4e89" stroke-width="2"/> <text x="40" y="100" font-size="13" text-anchor="middle" fill="#1d4e89" font-family="Georgia">absorbed</text>
<text x="160" y="100" font-size="13" text-anchor="middle" fill="#1d4e89" font-family="Georgia">kept</text></svg>""",
"port": """<svg viewBox="0 0 200 140" class="room-art"><rect x="0" y="95" width="200" height="45" fill="#1d4e89"/>
<g stroke="#9cc7f0" transform="translate(0,110) scale(.5)">""" + WAVES + """</g> <g transform="translate(20,72)"><path d="M0 20 L50 20 L44 30 L6 30 Z" fill="#7a4b2a"/><line x1="25" y1="20" x2="25" y2="-10" stroke="#7a4b2a" stroke-width="2"/></g>
<rect x="110" y="30" width="70" height="65" fill="#f7f3ea" stroke="#b08d57" stroke-width="2"/>
<rect x="120" y="45" width="50" height="35" fill="#f2c14e" opacity=".35"/>
<g stroke="#b08d57" stroke-width="2"><line x1="122" y1="78" x2="168" y2="78"/> <line x1="145" y1="78" x2="145" y2="55"/>
<line x1="125" y1="78" x2="125" y2="62"/><line x1="130" y1="78" x2="130" y2="62"/><line x1="135" y1="78" x2="135" y2="62"/><line x1="140" y1="78" x2="140" y2="62"/>
<line x1="150" y1="78" x2="150" y2="62"/><line x1="155" y1="78" x2="155" y2="62"/><line x1="160" y1="78" x2="160" y2="62"/><line x1="165" y1="78" x2="165" y2="62"/></g>
<g fill="#e8762b"><circle cx="145" cy="51" r="2.5"/><circle cx="125" cy="58" r="2"/><circle cx="130" cy="58" r="2"/><circle cx="135" cy="58" r="2"/><circle cx="140" cy="58" r="2"/>
<circle cx="150" cy="58" r="2"/><circle cx="155" cy="58" r="2"/><circle cx="160" cy="58" r="2"/><circle cx="165" cy="58" r="2"/></g></svg>""",
"candle": """<svg viewBox="0 0 200 140" class="room-art"><rect x="85" y="60" width="30" height="65" fill="#e9e2d0"/>
<rect x="75" y="122" width="50" height="8" fill="#8a7a5a"/><line x1="100" y1="60" x2="100" y2="50" stroke="#333" stroke-width="2"/>
<path d="M100 22 C112 38 110 50 100 52 C90 50 88 38 100 22 Z" fill="#f2c14e"/> <path d="M100 34 C105 42 104 48 100 49 C96 48 95 42 100 34 Z" fill="#e8762b"/> </svg>""",
"museum": """<svg viewBox="0 0 200 140" class="room-art"><path d="M25 50 L100 18 L175 50 Z" fill="#b08d57"/>
<rect x="30" y="50" width="140" height="10" fill="#d8c8a4"/><g fill="#f7f3ea" stroke="#b08d57">
<rect x="42" y="62" width="14" height="52"/><rect x="72" y="62" width="14" height="52"/><rect x="114" y="62" width="14" height="52"/><rect x="144" y="62" width="14" height="52"/></g>
<rect x="25" y="114" width="150" height="14" fill="#d8c8a4"/><path d="M100 70 l9 15 h-18 z M100 90 l9 -15 h-18 z" fill="none" stroke="#1d4e89" stroke-width="2.5"/></svg>""",
}

DOOR = """<svg viewBox="0 0 80 110" class="door-svg"><path d="M5 110 V40 a35 35 0 0 1 70 0 V110 Z" fill="{c}"/>
<path d="M14 110 V42 a26 26 0 0 1 52 0 V110 Z" fill="none" stroke="#f2c14e" stroke-width="2"/><circle cx="60" cy="72" r="3.5" fill="#f2c14e"/></svg>"""
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Hand-drawn scenes of Salonika in the early 1900s (postcard style)
# ---------------------------------------------------------------------------
import random

def _interp(points, x):
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        if x1 <= x <= x2:
            return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
    return points[-1][1]

def _minaret(x, base, top, c="#efe4cc"):
    return (f'<rect x="{x-3}" y="{top}" width="6" height="{base-top}" fill="{c}" stroke="#8a7458" stroke-width=".6"/>'
            f'<rect x="{x-5}" y="{top+12}" width="10" height="3" fill="#8a7458"/>'
            f'<path d="M{x-3} {top} L{x} {top-14} L{x+3} {top} Z" fill="#6f5a43"/>')

def _person(x, y, s=1.0, coat="#4a3a2c", fez=False, dress=False, load=False):
    h = []
    if dress:
        h.append(f'<path d="M{x-5*s} {y-28*s} L{x+5*s} {y-28*s} L{x+10*s} {y} L{x-10*s} {y} Z" fill="{coat}"/>')
        h.append(f'<path d="M{x-6*s} {y-40*s} Q{x} {y-48*s} {x+6*s} {y-40*s} L{x+6*s} {y-30*s} L{x-6*s} {y-30*s} Z" fill="#7a5a7a"/>')
    else:
        h.append(f'<path d="M{x-6*s} {y-30*s} L{x+6*s} {y-30*s} L{x+7*s} {y-12*s} L{x-7*s} {y-12*s} Z" fill="{coat}"/>')
        h.append(f'<line x1="{x-3*s}" y1="{y-12*s}" x2="{x-4*s}" y2="{y}" stroke="#2b2520" stroke-width="{3*s}"/>')
        h.append(f'<line x1="{x+3*s}" y1="{y-12*s}" x2="{x+4*s}" y2="{y}" stroke="#2b2520" stroke-width="{3*s}"/>')
    h.append(f'<circle cx="{x}" cy="{y-35*s}" r="{5*s}" fill="#d9b38c"/>')
    if fez:
        h.append(f'<path d="M{x-4*s} {y-38*s} L{x+4*s} {y-38*s} L{x+3*s} {y-45*s} L{x-3*s} {y-45*s} Z" fill="#a8322d"/>')
    if load:
        h.append(f'<rect x="{x-9*s}" y="{y-56*s}" width="18" height="14" fill="#9a7650" stroke="#5c4632" transform="rotate(-6 {x} {y-50*s})"/>')
    return "".join(h)

FRAME_DEFS = """<defs>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" result="n"/>
<feColorMatrix type="matrix" values="0 0 0 0 .45  0 0 0 0 .35  0 0 0 0 .2  0 0 0 .08 0"/><feBlend in="SourceGraphic" mode="multiply"/></filter>
</defs>"""

def panorama():
    random.seed(7)
    W, H = 800, 440
    hill = [(0, 215), (80, 182), (160, 152), (260, 140), (340, 136), (430, 116), (520, 122), (600, 112), (700, 140), (800, 165)]
    o = [f'<svg viewBox="0 0 {W} {H}" class="scene" role="img" aria-label="Illustration of Salonika in the early 1900s: harbor, White Tower, Rotunda and minarets">',
         FRAME_DEFS,
         '<defs><linearGradient id="pSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9cdb0"/><stop offset="1" stop-color="#f1e6cc"/> </linearGradient>'
         '<linearGradient id="pSea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7c95a3"/><stop offset="1" stop-color="#4d6676"/></linearGradient> </defs>',
         f'<rect width="{W}" height="{H}" fill="url(#pSky)"/>',
         '<g fill="#fbf5e6" opacity=".7"><ellipse cx="150" cy="60" rx="60" ry="10"/><ellipse cx="190" cy="52" rx="40" ry="9"/><ellipse cx="560" cy="45" rx="70" ry="9"/></g>']
    # hill
    pts = " ".join(f"L{x} {y}" for x, y in hill)
    o.append(f'<path d="M0 300 {pts} L800 300 Z" fill="#bfa77f"/>')
    # city walls along the ridge + the fortress at the top
    wall = " ".join(f"{x},{y+6}" for x, y in hill[2:8])
    o.append(f'<polyline points="{wall}" fill="none" stroke="#8d7556" stroke-width="3"/>')
    for x, y in hill[2:8]:
        o.append(f'<rect x="{x-5}" y="{y-6}" width="10" height="14" fill="#a68b66" stroke="#7a6247" stroke-width=".6"/>')
    o.append('<g fill="#a68b66" stroke="#7a6247" stroke-width=".8"><rect x="410" y="96" width="40" height="22"/>'
             '<rect x="404" y="88" width="12" height="30"/><rect x="444" y="88" width="12" height="30"/><rect x="424" y="82" width="12" height="20"/></g>')
    # houses on the hill
    houses = []
    for _ in range(230):
        x = random.uniform(0, 790)
        top = _interp(hill, x) + 10
        y = random.uniform(top, 285)
        houses.append((y, x))
    houses.sort()
    walls = ["#efe2c6", "#e6d3b0", "#f4ead6", "#dcc7a2"]
    # The houses are drawn in the browser from this short list of numbers,
    # which keeps the embed code small enough to copy and paste easily.
    data = []
    for y, x in houses:
        w = round(random.uniform(12, 22)); h = round(random.uniform(8, 13))
        c = walls.index(random.choice(walls))
        data += [round(x), round(y), w, h, c]
    o.append('<g id="houses" stroke="#a08866" stroke-width=".4"></g>')
    # (the script has to sit outside the <svg>, so it is added after </svg> below)
    houses_js = ('<script>(function(){var d=[' + ",".join(map(str, data)) + '],C=' + str(walls).replace("'", '"') + ',s="";'
             'for(var i=0;i<d.length;i+=5){var x=d[i],y=d[i+1],w=d[i+2],h=d[i+3];'
             's+=\'<rect x="\'+x+\'" y="\'+y+\'" width="\'+w+\'" height="\'+h+\'" fill="\'+C[d[i+4]]+\'"/>\''
             '+\'<path d="M\'+(x-1)+\' \'+y+\'l\'+(w/2+1)+\' -5l\'+(w/2+1)+\' 5z" fill="#9b5f3e" stroke="none"/>\''
             '+\'<path d="M\'+(x+w/2-1.5)+\' \'+(y+3)+\'h3v3.5h-3z" fill="#6d5a45" stroke="none"/>\';}'
             'document.getElementById("houses").innerHTML=s;})();</script>')
    # domes and minarets
    o.append('<g><rect x="278" y="214" width="46" height="34" fill="#d7c09a" stroke="#8a7458"/>'
             '<path d="M274 216 A27 22 0 0 1 328 216 Z" fill="#b39771" stroke="#8a7458"/></g>')       # Rotunda
    o.append(_minaret(338, 248, 168))
    o.append('<g><rect x="452" y="228" width="44" height="26" fill="#e2cfaa" stroke="#8a7458"/>'
             '<path d="M456 230 A18 16 0 0 1 492 230 Z" fill="#a98d68"/></g>')
    for x, b, t in [(120, 262, 196), (205, 250, 186), (520, 246, 182), (610, 240, 178), (740, 262, 206)]:
        o.append(_minaret(x, b, t))
    # waterfront row of tall buildings
    x = 0
    while x < 610:
        w = random.choice([46, 54, 62]); h = random.choice([30, 36, 42])
        c = random.choice(["#efe4cc", "#e8d6b4", "#f5ecd9"])
        o.append(f'<rect x="{x}" y="{302-h}" width="{w}" height="{h}" fill="{c}" stroke="#8a7458" stroke-width=".6"/>')
        o.append(f'<rect x="{x-1}" y="{300-h}" width="{w+2}" height="3" fill="#9a8466"/>')
        win = "".join(f"M{wx} {wy}h4v6h-4z" for wy in range(302 - h + 7, 296, 10) for wx in range(x + 5, x + w - 5, 9))
        o.append(f'<path d="{win}" fill="#5d4d3d"/>')
        x += w + 2
    # quay, tram wire, tram
    o.append('<rect x="0" y="302" width="800" height="18" fill="#d6c4a0"/><line x1="0" y1="286" x2="800" y2="286" stroke="#4a3d31" stroke-width=".8"/>')
    o.append('<g transform="translate(470,288)"><rect x="0" y="4" width="56" height="22" rx="3" fill="#b7894f" stroke="#5c4632"/>'
             '<rect x="-3" y="2" width="62" height="4" fill="#7a5a36"/>'
             + "".join(f'<rect x="{4+i*10}" y="9" width="7" height="8" fill="#f3e6c6"/>' for i in range(5)) +
             '<line x1="28" y1="2" x2="40" y2="-2" stroke="#3b3027" stroke-width="1.5"/>'
             '<circle cx="12" cy="28" r="3" fill="#3b3027"/><circle cx="44" cy="28" r="3" fill="#3b3027"/></g>')
    o.append(_person(560, 318, .45, fez=True) + _person(585, 318, .45, dress=True) + _person(420, 318, .45, coat="#3b4a5a"))
    # White Tower on the quay
    o.append('<g stroke="#8a7458" stroke-width=".8"><rect x="640" y="218" width="52" height="102" fill="#f4ecd9"/>'
             '<rect x="634" y="212" width="64" height="8" fill="#e6d8bb"/>'
             + "".join(f'<rect x="{634+i*11}" y="205" width="7" height="7" fill="#e6d8bb"/>' for i in range(6)) +
             '<rect x="654" y="188" width="24" height="18" fill="#f4ecd9"/></g>'
             '<g fill="#5d4d3d"><rect x="662" y="232" width="7" height="11" rx="3"/><rect x="650" y="262" width="5" height="9" rx="2"/>'
             '<rect x="677" y="262" width="5" height="9" rx="2"/><rect x="662" y="290" width="7" height="11" rx="3"/></g>')
    # sea
    o.append(f'<rect x="0" y="320" width="{W}" height="{H-320}" fill="url(#pSea)"/>')
    for y in range(332, H, 16):
        off = (y * 7) % 40
        o.append(f'<path d="M{-off} {y} ' + " ".join(f"q10 -4 20 0 t20 0" for _ in range(22)) + '" fill="none" stroke="#a9c0cc" stroke-width="1.2" opacity=".6"/>')
    # steamship
    o.append('<g transform="translate(70,330)">'
             '<path d="M0 30 L190 30 L176 52 L14 52 Z" fill="#2f2a26"/><rect x="0" y="27" width="190" height="4" fill="#9a2b25"/>'
             '<rect x="40" y="14" width="110" height="14" fill="#efe4cc" stroke="#5c4632" stroke-width=".6"/>'
             + "".join(f'<circle cx="{50+i*12}" cy="21" r="2" fill="#5c4632"/>' for i in range(9)) +
             '<rect x="70" y="-12" width="12" height="27" fill="#a8322d"/><rect x="70" y="-12" width="12" height="5" fill="#2f2a26"/>'
             '<rect x="104" y="-12" width="12" height="27" fill="#a8322d"/><rect x="104" y="-12" width="12" height="5" fill="#2f2a26"/>'
             '<line x1="20" y1="28" x2="24" y2="-30" stroke="#3b3027" stroke-width="1.5"/><line x1="170" y1="28" x2="166" y2="-26" stroke="#3b3027" stroke-width="1.5"/>'
             '<line x1="24" y1="-30" x2="166" y2="-26" stroke="#3b3027" stroke-width=".6"/>'
             '<g fill="#8f8a84" opacity=".7"><circle cx="80" cy="-20" r="7"/> <circle cx="90" cy="-32" r="9"/><circle cx="104" cy="-44" r="11"/></g></g>')
    # caiques (sailing boats)
    for bx, by in [(380, 372), (560, 395), (310, 410)]:
        o.append(f'<g transform="translate({bx},{by})"><path d="M0 12 Q30 22 60 12 L54 20 Q30 26 6 20 Z" fill="#7a4b2a"/>'
                 f'<line x1="30" y1="14" x2="30" y2="-30" stroke="#3b3027" stroke-width="1.5"/>'
                 f'<path d="M31 -28 L54 8 L31 8 Z" fill="#f4ecd9" stroke="#a08866" stroke-width=".6"/>'
                 f'<path d="M29 -20 L10 8 L29 8 Z" fill="#e7d8b8" stroke="#a08866" stroke-width=".6"/></g>')
    # postcard frame
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="#fbf5e6" stroke-width="14"/>'
             f'<rect x="8" y="8" width="{W-16}" height="{H-16}" fill="none" stroke="#8a7458" stroke-width="1"/>'
             '<g transform="translate(706,22)"><rect width="66" height="80" fill="#f4ecd9" stroke="#8a7458" stroke-dasharray="3 2"/>'
             '<rect x="6" y="6" width="54" height="56" fill="#cfe0ea"/><rect x="26" y="22" width="14" height="40" fill="#fbf5e6" stroke="#8a7458" stroke-width=".6"/>'
             '<rect x="23" y="18" width="20" height="5" fill="#fbf5e6" stroke="#8a7458" stroke-width=".6"/><rect x="6" y="54" width="54" height="8" fill="#5f7f95"/>'
             '<text x="33" y="74" font-size="8" text-anchor="middle" fill="#5c4632" font-family="Georgia">SALONIKA</text></g>'
             f'<text x="28" y="{H-26}" font-size="22" fill="#fbf5e6" font-family="Georgia" font-style="italic" stroke="#4a3d31" stroke-width=".6">Salonika</text>')
    o.append(f'<rect width="{W}" height="{H}" filter="url(#paper)" fill="#fff" opacity=".35" style="mix-blend-mode:multiply"/>')
    o.append("</svg>" + houses_js)
    return "".join(o)

def street():
    W, H = 640, 360
    o = [f'<svg viewBox="0 0 {W} {H}" class="scene" role="img" aria-label="Illustration of a street in a Jewish neighborhood of Salonika">',
         '<defs><pattern id="cob" width="18" height="10" patternUnits="userSpaceOnUse"><rect width="18" height="10" fill="#b8a27c"/>'
         '<ellipse cx="5" cy="5" rx="4" ry="3" fill="#a48e69"/><ellipse cx="14" cy="2" rx="4" ry="2.5" fill="#a48e69"/><ellipse cx="14" cy="9" rx="4" ry="2.5" fill="#a48e69"/></pattern>'
         '<linearGradient id="sSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd0da"/><stop offset="1" stop-color="#efe6d0"/></linearGradient> </defs>',
         f'<rect width="{W}" height="{H}" fill="url(#sSky)"/>',
         f'<rect y="290" width="{W}" height="70" fill="url(#cob)"/>']

    def house(x0, w, wall, upper):
        g = [f'<rect x="{x0+8}" y="200" width="{w-16}" height="90" fill="{wall}" stroke="#8a7458"/>',
             f'<rect x="{x0}" y="128" width="{w}" height="74" fill="{upper}" stroke="#8a7458"/>',
             f'<path d="M{x0+8} 202 L{x0+2} 202 L{x0+8} 214 Z M{x0+w-8} 202 L{x0+w-2} 202 L{x0+w-8} 214 Z" fill="#7a5a36"/>',
             f'<path d="M{x0-8} 130 L{x0+w/2} 100 L{x0+w+8} 130 Z" fill="#9b5f3e" stroke="#6d4129"/>',
             f'<rect x="{x0+w/2-20}" y="138" width="40" height="52" fill="{upper}" stroke="#6d4129" stroke-width="1.5"/>',
             f'<rect x="{x0+w/2-14}" y="146" width="12" height="20" fill="#5d4d3d"/><rect x="{x0+w/2+2}" y="146" width="12" height="20" fill="#5d4d3d"/>',
             f'<path d="M{x0+w/2-20} 190 L{x0+w/2} 200 L{x0+w/2+20} 190 Z" fill="#7a5a36"/>',
             f'<rect x="{x0+8}" y="146" width="12" height="22" fill="#5f7f95"/> <rect x="{x0+w-20}" y="146" width="12" height="22" fill="#5f7f95"/>',
             f'<path d="M{x0+20} 290 V250 a12 12 0 0 1 24 0 V290 Z" fill="#6d4129"/>',
             f'<rect x="{x0+w-46}" y="232" width="22" height="26" fill="#5d4d3d"/>'
             + "".join(f'<line x1="{x0+w-46}" y1="{236+i*5}" x2="{x0+w-24}" y2="{236+i*5}" stroke="#8a7458"/>' for i in range(5))]
        return "".join(g)

    o.append(house(10, 120, "#e7d6b3", "#f2e7cf"))
    o.append(house(142, 118, "#dcc49b", "#ead9b6"))
    # synagogue
    o.append('<g stroke="#8a7458"><rect x="272" y="118" width="140" height="172" fill="#efe4cc"/>'
             '<path d="M264 120 L342 84 L420 120 Z" fill="#b39771"/>'
             '<path d="M322 290 V236 a20 20 0 0 1 40 0 V290 Z" fill="#6d4129"/>'
             '<path d="M286 230 V196 a10 10 0 0 1 20 0 V230 Z" fill="#5f7f95"/> <path d="M378 230 V196 a10 10 0 0 1 20 0 V230 Z" fill="#5f7f95"/>'
             '<circle cx="342" cy="156" r="20" fill="#5f7f95"/></g>'
             '<path d="M342 142 L354 163 L330 163 Z M342 170 L354 149 L330 149 Z" fill="none" stroke="#f2c14e" stroke-width="2"/>')
    o.append(house(424, 112, "#e7d6b3", "#f4ead6"))
    o.append(house(546, 94, "#dcc49b", "#ead9b6"))
    # laundry line + lamp
    o.append('<path d="M130 160 Q136 170 142 160" fill="none" stroke="#5c4632"/>'
             '<path d="M536 150 Q541 162 546 150" stroke="#5c4632" fill="none"/>'
             '<rect x="538" y="153" width="6" height="8" fill="#f4ecd9"/>')
    o.append('<g><rect x="257" y="210" width="4" height="100" fill="#3b3027"/> <path d="M251 210 L267 210 L263 196 L255 196 Z" fill="#f2d68a" stroke="#3b3027"/>'
             '<path d="M253 196 L259 188 L265 196 Z" fill="#3b3027"/></g>')
    # people
    o.append(_person(110, 330, 1.1, coat="#3b4a5a", fez=True))
    o.append(_person(200, 338, 1.2, coat="#5c4632", load=True))
    o.append(_person(450, 334, 1.1, coat="#4a3a2c", dress=True))
    o.append(_person(478, 340, .8, coat="#6b5a3e"))
    o.append(_person(580, 332, 1.1, coat="#2f3a46", fez=True))
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="#fbf5e6" stroke-width="12"/>')
    o.append('</svg>')
    return "".join(o)

def market_and_shabbat():
    W, H = 640, 280
    o = [f'<svg viewBox="0 0 {W} {H}" class="scene" role="img" aria-label="Illustration: a market stall and a Shabbat table">',
         '<rect width="320" height="280" fill="#efe2c4"/><rect x="320" width="320" height="280" fill="#3e3550"/>']
    # market stall
    for i in range(6):
        o.append(f'<rect x="{10+i*50}" y="30" width="50" height="36" fill="{"#a8322d" if i%2==0 else "#f4ecd9"}"/>')
    o.append("".join(f'<path d="M{10+i*25} 66 a12.5 10 0 0 0 25 0 Z" fill="{"#a8322d" if i%2==0 else "#f4ecd9"}"/>' for i in range(12)))
    o.append('<rect x="14" y="66" width="5" height="150" fill="#6d4129"/><rect x="301" y="66" width="5" height="150" fill="#6d4129"/>')
    for lx in (70, 160, 250):
        o.append(f'<line x1="{lx}" y1="76" x2="{lx}" y2="92" stroke="#3b3027"/> <path d="M{lx-7} 92 h14 l-3 16 h-8 Z" fill="#c98b2b" stroke="#6d4129"/>')
    o.append(_person(160, 180, 1.3, coat="#3b4a5a", fez=True))
    o.append('<rect x="20" y="168" width="282" height="48" fill="#8a5a33" stroke="#5c3a22"/>')
    for sx, c in [(40, "#d97a2b"), (95, "#b0402e"), (150, "#e2b33c"), (205, "#6f8a3e"), (258, "#9b6a3e")]:
        o.append(f'<path d="M{sx} 168 q-4 -26 6 -30 h24 q10 4 6 30 Z" fill="#cdb68c" stroke="#8a7458"/>'
                 f'<ellipse cx="{sx+18}" cy="140" rx="14" ry="6" fill="{c}"/>')
    o.append('<text x="160" y="250" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="17" fill="#5c4632">In the market</text>')
    # Shabbat table
    o.append('<rect x="360" y="40" width="70" height="90" fill="#2b2540" stroke="#8a7458"/><line x1="395" y1="40" x2="395" y2="130" stroke="#8a7458"/>'
             '<circle cx="410" cy="62" r="2" fill="#f4ecd9"/><circle cx="378" cy="84" r="1.5" fill="#f4ecd9"/><circle cx="420" cy="100" r="1.5" fill="#f4ecd9"/>')
    o.append('<path d="M330 180 L630 180 L630 216 L330 216 Z" fill="#f7f3ea"/>'
             + "".join(f'<path d="M{334+i*12} 216 l6 8 l6 -8" fill="#f7f3ea"/>' for i in range(25)))
    for cx in (430, 470):
        o.append(f'<circle cx="{cx}" cy="112" r="22" fill="#f2c14e" opacity=".18"/>'
                 f'<rect x="{cx-3}" y="122" width="6" height="40" fill="#f4ecd9"/>'
                 f'<path d="M{cx-9} 180 L{cx+9} 180 L{cx+3} 162 L{cx-3} 162 Z" fill="#c9a24a"/>'
                 f'<path d="M{cx} 104 C{cx+6} 112 {cx+5} 120 {cx} 121 C{cx-5} 120 {cx-6} 112 {cx} 104 Z" fill="#f2c14e"/>')
    o.append('<rect x="505" y="150" width="70" height="30" rx="12" fill="#5f7f95" stroke="#c9a24a" stroke-width="2"/>'
             '<path d="M520 165 h40" stroke="#c9a24a" stroke-dasharray="3 3"/>')
    o.append('<path d="M592 146 h22 q0 20 -11 22 v8 h8 v4 h-22 v-4 h8 v-8 q-11 -2 -11 -22 Z" fill="#c9a24a"/>')
    o.append('<text x="480" y="250" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="17" fill="#f2e7cf">At the Shabbat table</text>')
    o.append(f'<rect width="{W}" height="{H}" fill="none" stroke="#fbf5e6" stroke-width="12"/></svg>')
    return "".join(o)

def port_shabbat():
    W, H = 640, 330
    o = [f'<svg viewBox="0 0 {W} {H}" class="scene" role="img" aria-label="Illustration of the port at rest on Shabbat">',
         '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f3458"/><stop offset=".6" stop-color="#8d6a78"/><stop offset="1" stop-color="#e0a46e"/></linearGradient></defs>',
         f'<rect width="{W}" height="235" fill="url(#dusk)"/>',
         '<path d="M500 34 a22 22 0 1 0 0 44 a17 17 0 1 1 0 -44 Z" fill="#f4ecd9"/>']
    for sx, sy in [(120, 40), (210, 70), (330, 30)]:
        o.append(f'<path d="M{sx} {sy-5} L{sx+1.5} {sy-1.5} L{sx+5} {sy} L{sx+1.5} {sy+1.5} L{sx} {sy+5} L{sx-1.5} {sy+1.5} L{sx-5} {sy} L{sx-1.5} {sy-1.5} Z" fill="#fbf5e6"/>')
    # warehouses with shutters closed, upper windows with candles
    x = 0
    i = 0
    while x < 520:
        w = 78
        o.append(f'<rect x="{x}" y="140" width="{w}" height="90" fill="#6b5a4a" stroke="#3b3027"/>'
                 f'<path d="M{x-2} 140 L{x+w/2} 122 L{x+w+2} 140 Z" fill="#4a3a2c"/>'
                 f'<rect x="{x+14}" y="186" width="50" height="44" fill="#4a3d31"/>'
                 + "".join(f'<line x1="{x+14}" y1="{190+k*6}" x2="{x+64}" y2="{190+k*6}" stroke="#2b2520"/>' for k in range(7)))
        for wx in (x + 14, x + 46):
            lit = (i + wx) % 3 != 0
            o.append(f'<rect x="{wx}" y="152" width="18" height="22" fill="{"#f2c66e" if lit else "#3b3027"}"/>')
            if lit:
                o.append(f'<rect x="{wx+5}" y="164" width="2" height="7" fill="#fff"/><rect x="{wx+11}" y="164" width="2" height="7" fill="#fff"/>'
                         f'<circle cx="{wx+6}" cy="162" r="1.6" fill="#e8762b"/> <circle cx="{wx+12}" cy="162" r="1.6" fill="#e8762b"/>')
        x += w + 4
        i += 1
    # White Tower silhouette
    o.append('<g fill="#3a3346"><rect x="560" y="120" width="44" height="115"/> <rect x="554" y="114" width="56" height="8"/>'
             + "".join(f'<rect x="{554+k*10}" y="107" width="6" height="7"/>' for k in range(6)) +
             '<rect x="572" y="92" width="20" height="16"/></g>')
    # idle crane
    o.append('<g stroke="#2b2520" stroke-width="3" fill="none"><line x1="530" y1="232" x2="530" y2="120"/><line x1="530" y1="122" x2="470" y2="150"/>'
             '<line x1="470" y1="150" x2="470" y2="175" stroke-width="1"/></g>')
    o.append(f'<rect y="230" width="{W}" height="14" fill="#5c4f42"/>')
    o.append(f'<rect y="244" width="{W}" height="{H-244}" fill="#2c3a52"/>')
    for y in range(256, H, 14):
        o.append(f'<line x1="{(y*13)%90}" y1="{y}" x2="{(y*13)%90+60}" y2="{y}" stroke="#8d9bb0" opacity=".5"/>'
                 f'<line x1="{(y*7)%120+300}" y1="{y}" x2="{(y*7)%120+380}" y2="{y}" stroke="#8d9bb0" opacity=".5"/>')
    o.append('<g opacity=".55" fill="#f2c66e"><rect x="30" y="250" width="8" height="40"/><rect x="200" y="250" width="8" height="34"/><rect x="380" y="250" width="8" height="44"/></g>')
    # moored ships, sails furled
    for bx in (60, 250, 400):
        o.append(f'<g transform="translate({bx},250)"><path d="M0 0 L120 0 L108 22 L12 22 Z" fill="#1f1b18"/>'
                 f'<line x1="40" y1="0" x2="40" y2="-90" stroke="#1f1b18" stroke-width="2.5"/><line x1="84" y1="0" x2="84" y2="-74" stroke="#1f1b18" stroke-width="2.5"/>'
                 f'<line x1="22" y1="-70" x2="58" y2="-70" stroke="#d8cbb0" stroke-width="4"/><line x1="68" y1="-56" x2="100" y2="-56" stroke="#d8cbb0" stroke-width="4"/>'
                 f'<line x1="40" y1="-90" x2="0" y2="0" stroke="#1f1b18" stroke-width=".7"/><line x1="84" y1="-74" x2="120" y2="0" stroke="#1f1b18" stroke-width=".7"/></g>')
    o.append(f'<rect width="{W}" height="{H}" fill="none" stroke="#fbf5e6" stroke-width="12"/></svg>')
    return "".join(o)

def memorial_museum():
    W, H = 640, 260
    o = [f'<svg viewBox="0 0 {W} {H}" class="scene" role="img" aria-label="Illustration of a museum of remembrance">',
         f'<rect width="{W}" height="{H}" fill="#e3ecf0"/><rect y="200" width="{W}" height="60" fill="#cdbf9e"/>',
         '<path d="M170 80 L320 30 L470 80 Z" fill="#b08d57"/><rect x="180" y="80" width="280" height="14" fill="#d8c8a4"/>'
         + "".join(f'<rect x="{196+i*52}" y="96" width="22" height="98" fill="#f7f3ea" stroke="#b08d57"/>' for i in range(6)) +
         '<rect x="170" y="194" width="300" height="10" fill="#d8c8a4"/><rect x="160" y="204" width="320" height="8" fill="#c4b38c"/>'
         '<path d="M320 44 l10 17 h-20 z M320 66 l10 -17 h-20 z" fill="none" stroke="#1d4e89" stroke-width="2.5"/>',
         '<g><circle cx="80" cy="150" r="34" fill="#6c8a6a"/><circle cx="60" cy="170" r="24" fill="#5f7d5d"/><rect x="76" y="170" width="8" height="40" fill="#6d4129"/></g>'
         '<g><circle cx="560" cy="150" r="34" fill="#6c8a6a"/><circle cx="584" cy="170" r="24" fill="#5f7d5d"/><rect x="556" y="170" width="8" height="40" fill="#6d4129"/></g>']
    o.append(_person(250, 240, 1, coat="#3b4a5a") + _person(268, 244, .75, coat="#7a4b2a") + _person(400, 240, 1, coat="#5c4632", dress=True))
    o.append(f'<rect width="{W}" height="{H}" fill="none" stroke="#fbf5e6" stroke-width="12"/></svg>')
    return "".join(o)

SCENES = {
    "outside": (panorama, "Salonika in the early 1900s: steamships and sailboats in the harbor, a tram along the waterfront, the White Tower, the Rotunda with its minaret, and houses climbing the hill up to the old city walls. (Illustration in the style of a postcard of the time.)"),
    "room1": (street, "A street in a Jewish neighborhood of Salonika in the early 1900s, with Ottoman-style houses whose upper floors stick out over the street, and a synagogue in the middle. (Illustration.)"),
    "room2": (market_and_shabbat, "Left: a market stall, where daily business happened with Greek, Turkish, and Balkan neighbors. Right: a Shabbat table with candles, challah, and a kiddush cup. (Illustration.)"),
    "room3": (port_shabbat, "Friday evening at the port: warehouses shuttered, ships at rest, and Shabbat candles glowing in the windows, with the White Tower on the waterfront. (Illustration.)"),
    "room5": (memorial_museum, "A place to remember. (Illustration — this is not the real design of the museum.)"),
}

def e(t): return escape(t, quote=True)

def source_html(url):
    if not url: return ""
    return f'<p class="src">Source: <a href="{e(url)}" target="_blank" rel="noopener">{e(url)}</a></p>'

TIMELINE = [
    ("1492", "Jews are expelled from Spain and settle in the Ottoman Empire, keeping their Judeo-Spanish language.", "room2"),
    ("1520", "The Talmud Torah Hagadol school is founded in Thessaloniki.", "room1"),
    ("1933", "Rabbi Zvi Koretz is appointed Chief Rabbi of Salonika.", "room1"),
    ("1935", "The Jewish population of Thessaloniki is 60,000.", "room1"),
    ("April 1941", "Nazi Germany invades and occupies the city.", "room4"),
    ("July 11, 1942", "Black Sabbath: 9000 Jewish men are ordered to Liberty Square.", "room4"),
    ("1943", "Almost the entire community is deported to Nazi camps.", "room4"),
    ("Today", "Greece's Holocaust museum is being built in Thessaloniki.", "room5"),
]

# Real historical photos, hot-linked from Wikimedia Commons (public domain / free licenses)
PHOTOS = {
    "outside": [
        ("White_tower_1912.jpg", "The White Tower on the Salonika waterfront, 1912.", "Wikimedia Commons, public domain"),
    ],
    "room1": [
        ("Jews_in_many_lands,_Catalan_Synagogue_at_Salonica.jpg", "The Catalan Synagogue in Salonika, photographed before 1905.", "Elkan Nathan Adler, Jews in Many Lands (1905), via Wikimedia Commons, public domain"),
        ("Jews_in_many_lands,_The_Talmud_Torah_at_Salonica.jpg", "The Talmud Torah in Salonika, photographed before 1905.", "Elkan Nathan Adler, Jews in Many Lands (1905), via Wikimedia Commons, public domain"),
    ],
    "room2": [
        ("El_Avenir_9_January_1906.JPG", "El Avenir, a Ladino newspaper from Salonika, January 9, 1906.", "Wikimedia Commons, public domain"),
        ("Thessaloniki_Jewish_Women_Dancing_Postcard.jpg", "Postcard from before 1912: Jewish women of Salonika dancing.", "Wikimedia Commons, public domain"),
    ],
    "room3": [
        ("Salonica_Jewish_Fire_Department_May_11_1911_Fire_Chief_Selomo_Barzion.jpg", "The Salonika Jewish Fire Department, May 11, 1911, with Fire Chief Selomo Barzion.", "Wikimedia Commons, public domain"),
    ],
    "room4": [
        ("Bundesarchiv_Bild_101I-168-0894-22A,_Griechenland,_Saloniki,_Erfassung_von_Juden.jpg", "Registration of Jewish men in Salonika by the German occupiers, July 1942.", "Bundesarchiv, Bild 101I-168-0894-22A, via Wikimedia Commons, CC BY-SA 3.0 DE"),
    ],
}

def photo_url(f, w=900):
    return f"https://commons.wikimedia.org/wiki/Special:FilePath/{f}?width={w}"

def photo_page(f):
    return f"https://commons.wikimedia.org/wiki/File:{f}"

def photos_html(key):
    cards = "".join(
        f'<figure class="photo"><a href="{e(photo_page(f))}" target="_blank" rel="noopener">'
        f'<img src="{e(photo_url(f))}" alt="{e(cap)}" loading="lazy" onerror="imgFail(this)"></a>'
        f'<figcaption>{e(cap)}<span class="credit">Photo: {e(cred)}</span> </figcaption></figure>'
        for f, cap, cred in PHOTOS.get(key, []))
    return f'<div class="photos n{len(PHOTOS.get(key, []))}">{cards}</div>' if cards else ""

def gallery(key):
    ph = photos_html(key)
    ill = ""
    if key in SCENES:
        fn, cap = SCENES[key]
        ill = f'<figure class="gallery{" fallback" if ph else ""}"><div class="frame">{fn()}</div><figcaption>{e(cap)}</figcaption></figure>'
    return f'<div class="media">{ph}{ill}</div>'

CANDLES = """
<div class="exhibit candles-box">
  <h3>Light a Candle</h3>
  <p>Light a memorial candle in memory of the Jews of Salonika.</p>
  <div id="candles" class="candles" aria-live="polite"></div>
  <button class="btn small" onclick="lightCandle()">Light a candle</button>
  <p id="candleCount" class="src"></p>
</div>"""

def build_room(r):
    cards = "".join(
        f'<div class="exhibit"><h3>{e(h)}</h3><p>{e(t)}</p>{source_html(s)} </div>' for h, t, s in r["items"])
    reflect = ""
    if r["reflect"]:
        reflect = f'<div class="exhibit reflect"><h3>{e(r["reflect"][0])}</h3><p>{e(r["reflect"][1])}</p></div>'
    dark = " dark" if r.get("dark") else ""
    extra = CANDLES if r["id"] == "room4" else ""
    return f"""
<section class="slide room{dark}" id="{r['id']}">
  <div class="tiles"></div>
  <div class="room-head">{ART[r['art']]}<div><p class="kicker">{e(r['num'])}</p> <h2>{e(r['title'])}</h2><p class="tag">{e(r['tag'])}</p></div></div>
  {gallery(r['id'])}
  <div class="exhibits">{cards}{reflect}{extra}</div>
  <button class="back" onclick="go('lobby')">&larr; Back to Lobby</button> </section>"""

# ---------------------------------------------------------------------------
# Easter eggs: a chime when all six rooms are visited, and a bonus game
# ---------------------------------------------------------------------------
GAME_CSS = """
.bonus{margin-top:10px;font:inherit;font-size:.95rem;padding:8px 18px;border-radius:20px;border:2px solid #f2c14e;background:#f2c14e;color:#3b2a10;cursor:pointer}
.bonus[hidden]{display:none}
#game{position:fixed;inset:0;background:rgba(10,20,35,.88);display:none;z-index:50;padding:12px;overflow:auto}
#game.open{display:flex}
.gbox{margin:auto;background:#f4efe3;border-radius:14px;padding:14px;max-width:520px;width:100%;text-align:center;box-shadow:0 12px 40px rgba(0,0,0,.4)}
.gbox h3{color:#1d4e89;font-size:1.4rem}
.gbox p{margin:4px 0 8px;font-size:.92rem}
#gc{width:100%;height:auto;display:block;background:#1d4e89;border-radius:8px;touch-action:none}
.ghud{display:flex;justify-content:space-between;font-family:Arial,sans-serif;font-size:.9rem;margin:6px 2px}
.gpad{display:grid;grid-template-columns:repeat(3,52px);gap:6px;justify-content:center;margin:8px 0}
.gpad button,.gbtns button{font:inherit;min-height:44px;border-radius:10px;border:none;background:#1d4e89;color:#fff;cursor:pointer;font-size:1.1rem}
.gbtns{display:flex;gap:8px;justify-content:center}
.gbtns button{padding:0 16px;font-size:.95rem}
.gbtns .gclose{background:#7a4b2a}
"""

GAME_HTML = """
<div id="game" role="dialog" aria-label="Bonus game: Harbor Run">
  <div class="gbox">
    <h3>Bonus: Harbor Run</h3>
    <p>Sail your little caique around the port of Salonika and collect every gold coin before the seagulls catch you. Use the arrow keys or the buttons.</p>
    <div class="ghud"><span id="gscore">Coins: 0</span><span id="gmsg"></span><span id="glives">Boats: 3</span></div>
    <canvas id="gc" width="450" height="330" tabindex="0"></canvas>
    <div class="gpad"><span></span><button data-d="0,-1" aria-label="Up">&uarr;</button><span></span>
      <button data-d="-1,0" aria-label="Left">&larr;</button><button data-d="0,1" aria-label="Down">&darr;</button><button data-d="1,0" aria-label="Right">&rarr;</button></div>
    <div class="gbtns"><button onclick="gameStart()">New game</button><button class="gclose" onclick="gameClose()">Back to the museum</button></div>
  </div>
</div>
"""

GAME_JS = r"""
var chimed=false;
function chime(){
  try{var A=window.AudioContext||window.webkitAudioContext,a=new A(),t=a.currentTime;
  [523.25,659.25,783.99,1046.5].forEach(function(f,i){var o=a.createOscillator(),g=a.createGain(),s=t+i*.16;
    o.type='triangle';o.frequency.value=f;g.gain.setValueAtTime(0,s);g.gain.linearRampToValueAtTime(.25,s+.02);
    g.gain.exponentialRampToValueAtTime(.001,s+.7);o.connect(g);g.connect(a.destination);o.start(s);o.stop(s+.75);});}catch(e){}
}
function allVisited(){
  if(chimed)return; chimed=true; chime();
  document.getElementById('bonus').hidden=false;
}
var MAZE=["###############",
          "#.............#",
          "#.##.#####.##.#",
          "#.#.........#.#",
          "#.#.##.#.##.#.#",
          "#......G......#",
          "#.##.#.#.#.##.#",
          "#....#...#....#",
          "#.##.#####.##.#",
          "#......P......#",
          "###############"];
var G={},CELL=30;
function gameOpen(){document.getElementById('game').classList.add('open');gameStart();document.getElementById('gc').focus();}
function gameClose(){document.getElementById('game').classList.remove('open');clearInterval(G.timer);G.on=false;}
function gameStart(){
  clearInterval(G.timer);
  G.dots={};G.left=0;G.score=0;G.lives=3;G.tick=0;G.on=true;
  MAZE.forEach(function(r,y){for(var x=0;x<r.length;x++){var c=r[x];
    if(c!=='#'){if(c==='.'){G.dots[x+','+y]=1;G.left++;}}
    if(c==='P')G.start={x:x,y:y};if(c==='G')G.gstart={x:x,y:y};}});
  resetPositions();msg('');
  G.timer=setInterval(step,140);draw();
}
function resetPositions(){
  G.p={x:G.start.x,y:G.start.y,dx:0,dy:0,nx:0,ny:0};
  G.gulls=[{x:G.gstart.x,y:G.gstart.y,dx:-1,dy:0},{x:G.gstart.x,y:G.gstart.y,dx:1,dy:0},{x:G.gstart.x,y:G.gstart.y-2,dx:0,dy:1}];
}
function isOpen(x,y){return MAZE[y]&&MAZE[y][x]&&MAZE[y][x]!=='#';}
function msg(t){document.getElementById('gmsg').textContent=t;}
function steer(dx,dy){G.p.nx=dx;G.p.ny=dy;}
function step(){
  if(!G.on)return; G.tick++;
  var p=G.p;
  if(isOpen(p.x+p.nx,p.y+p.ny)&&(p.nx||p.ny)){p.dx=p.nx;p.dy=p.ny;}
  if(isOpen(p.x+p.dx,p.y+p.dy)){p.x+=p.dx;p.y+=p.dy;}
  var k=p.x+','+p.y; if(G.dots[k]){delete G.dots[k];G.left--;G.score++;}
  if(G.tick%2===0)G.gulls.forEach(moveGull);
  if(hit())return;
  if(G.left===0){G.on=false;clearInterval(G.timer);msg('You collected every coin!');chime();}
  draw();
}
function moveGull(g){
  var opts=[[1,0],[-1,0],[0,1],[0,-1]].filter(function(d){return isOpen(g.x+d[0],g.y+d[1])&&!(d[0]===-g.dx&&d[1]===-g.dy);});
  if(!opts.length)opts=[[-g.dx,-g.dy]];
  var d;
  if(Math.random()<.65){opts.sort(function(a,b){return dist(g.x+a[0],g.y+a[1])-dist(g.x+b[0],g.y+b[1]);});d=opts[0];}
  else d=opts[Math.floor(Math.random()*opts.length)];
  g.dx=d[0];g.dy=d[1];g.x+=d[0];g.y+=d[1];
}
function dist(x,y){return Math.abs(x-G.p.x)+Math.abs(y-G.p.y);}
function hit(){
  for(var i=0;i<G.gulls.length;i++){var g=G.gulls[i];
    if(g.x===G.p.x&&g.y===G.p.y){
      G.lives--;document.getElementById('glives').textContent='Boats: '+G.lives;
      if(G.lives<=0){G.on=false;clearInterval(G.timer);msg('The seagulls got you!');draw();return true;}
      msg('Caught! Try again');resetPositions();draw();return true;}}
  return false;
}
function draw(){
  var c=document.getElementById('gc'),x=c.getContext('2d');
  x.fillStyle='#2b5f93';x.fillRect(0,0,c.width,c.height);
  MAZE.forEach(function(r,y){for(var i=0;i<r.length;i++){
    if(r[i]==='#'){x.fillStyle='#e6d3b0';x.fillRect(i*CELL,y*CELL,CELL,CELL);x.fillStyle='#9b5f3e';x.fillRect(i*CELL,y*CELL,CELL,5);}
    else if(G.dots[i+','+y]){x.fillStyle='#f2c14e';x.beginPath();x.arc(i*CELL+15,y*CELL+15,4,0,7);x.fill();}}});
  // caique
  var px=G.p.x*CELL,py=G.p.y*CELL;
  x.fillStyle='#7a4b2a';x.beginPath();x.moveTo(px+3,py+19);x.lineTo(px+27,py+19);x.lineTo(px+22,py+26);x.lineTo(px+8,py+26);x.fill();
  x.fillStyle='#fbf5e6';x.beginPath();x.moveTo(px+15,py+3);x.lineTo(px+25,py+18);x.lineTo(px+15,py+18);x.fill();
  x.fillStyle='#3b3027';x.fillRect(px+14,py+3,2,16);
  // seagulls
  G.gulls.forEach(function(g){var gx=g.x*CELL+15,gy=g.y*CELL+15;
    x.strokeStyle='#ffffff';x.lineWidth=3;x.beginPath();x.moveTo(gx-11,gy-2);x.quadraticCurveTo(gx-5,gy-9,gx,gy);x.quadraticCurveTo(gx+5,gy-9,gx+11,gy-2);x.stroke();
    x.fillStyle='#f2a33a';x.fillRect(gx-1,gy,3,3);});
  document.getElementById('gscore').textContent='Coins: '+G.score;
  document.getElementById('glives').textContent='Boats: '+G.lives;
}
document.addEventListener('keydown',function(e){
  if(!G.on)return;var m={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0],w:[0,-1],s:[0,1],a:[-1,0],d:[1,0]}[e.key];
  if(m){steer(m[0],m[1]);e.preventDefault();}
});
document.querySelectorAll('.gpad button').forEach(function(b){
  b.addEventListener('pointerdown',function(e){var d=b.dataset.d.split(',');steer(+d[0],+d[1]);e.preventDefault();});
});
(function(){var c=document.getElementById('gc'),sx=0,sy=0;
  c.addEventListener('pointerdown',function(e){sx=e.clientX;sy=e.clientY;});
  c.addEventListener('pointerup',function(e){var dx=e.clientX-sx,dy=e.clientY-sy;
    if(Math.max(Math.abs(dx),Math.abs(dy))<20)return;
    if(Math.abs(dx)>Math.abs(dy))steer(dx>0?1:-1,0);else steer(0,dy>0?1:-1);});
})();
"""


# ---------------------------------------------------------------------------
# Easter egg: type "shabbat" anywhere on the page for a Shabbat song
# ---------------------------------------------------------------------------
SHAB_CSS = """
#shab{position:fixed;inset:0;background:rgba(12,16,40,.9);display:none;z-index:60;padding:12px;overflow:auto}
#shab.open{display:flex}
.sbox{margin:auto;background:#1f2a4a;color:#f4ecd9;border-radius:16px;padding:16px;max-width:560px;width:100%;text-align:center;box-shadow:0 12px 40px rgba(0,0,0,.5);border:2px solid #f2c14e}
.sbox h3{color:#f2c14e;font-size:1.7rem}
.sbox svg{width:100%;height:auto;display:block;border-radius:10px;margin:10px 0}
.lyrics{font-size:1.35rem;min-height:2em;letter-spacing:.02em}
.spothint{font-family:Arial,sans-serif;font-size:.8rem;color:#c9c2b0;margin:4px 0 0}
.sbtns{display:flex;gap:8px;justify-content:center;margin-top:8px}
.sbtns button{font:inherit;min-height:44px;padding:0 18px;border-radius:10px;border:none;cursor:pointer;background:#f2c14e;color:#2b2010}
.sbtns .sclose{background:#7a4b2a;color:#fff}
#shab.playing .dancer{animation:hop .42s ease-in-out infinite alternate}
#shab.playing .dancer.b{animation-delay:.21s}
@keyframes hop{from{transform:translateY(0)}to{transform:translateY(-7px)}}
#shab.playing .flame{animation:flick 1s infinite alternate;transform-box:fill-box;transform-origin:50% 100%}
"""

def _shab_scene():
    skin = "#e8c39e"
    def man_shtreimel(x):
        return (f'<g class="dancer"><path d="M{x-24} 250 L{x-20} 150 Q{x} 138 {x+20} 150 L{x+24} 250 Z" fill="#15151a"/>'
                f'<path d="M{x-6} 150 L{x} 175 L{x+6} 150 Z" fill="#f4ecd9"/>'
                f'<path d="M{x-20} 158 L{x-40} 120" stroke="#15151a" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M{x+20} 158 L{x+40} 120" stroke="#15151a" stroke-width="10" stroke-linecap="round"/>'
                f'<circle cx="{x-41}" cy="117" r="6" fill="{skin}"/><circle cx="{x+41}" cy="117" r="6" fill="{skin}"/>'
                f'<circle cx="{x}" cy="122" r="15" fill="{skin}"/>'
                f'<path d="M{x-14} 124 Q{x-13} 150 {x} 154 Q{x+13} 150 {x+14} 124 Q{x} 134 {x-14} 124 Z" fill="#5a3b24"/>'
                f'<path d="M{x-15} 118 q-5 8 0 14 q-5 6 0 12" fill="none" stroke="#5a3b24" stroke-width="2.5"/>'
                f'<path d="M{x+15} 118 q5 8 0 14 q5 6 0 12" fill="none" stroke="#5a3b24" stroke-width="2.5"/>'
                f'<ellipse cx="{x}" cy="108" rx="24" ry="8" fill="#7a4a24"/><rect x="{x-17}" y="94" width="34" height="14" rx="5" fill="#8b5a2b"/>'
                f'<ellipse cx="{x}" cy="95" rx="15" ry="4" fill="#15151a"/>'
                f'<circle cx="{x-5}" cy="121" r="1.6" fill="#2b2520"/><circle cx="{x+5}" cy="121" r="1.6" fill="#2b2520"/></g>')
    def man_hat(x):
        return (f'<g class="dancer b"><path d="M{x-24} 250 L{x-20} 150 Q{x} 138 {x+20} 150 L{x+24} 250 Z" fill="#1c1c24"/>'
                f'<path d="M{x-6} 150 L{x} 175 L{x+6} 150 Z" fill="#f4ecd9"/>'
                f'<path d="M{x-20} 158 L{x-38} 118" stroke="#1c1c24" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M{x+20} 158 L{x+38} 118" stroke="#1c1c24" stroke-width="10" stroke-linecap="round"/>'
                f'<circle cx="{x-39}" cy="115" r="6" fill="{skin}"/><circle cx="{x+39}" cy="115" r="6" fill="{skin}"/>'
                f'<circle cx="{x}" cy="122" r="15" fill="{skin}"/>'
                f'<path d="M{x-14} 124 Q{x-12} 156 {x} 160 Q{x+12} 156 {x+14} 124 Q{x} 134 {x-14} 124 Z" fill="#9a9a9a"/>'
                f'<ellipse cx="{x}" cy="109" rx="23" ry="5" fill="#0d0d12"/><path d="M{x-14} 109 L{x-12} 90 Q{x} 86 {x+12} 90 L{x+14} 109 Z" fill="#0d0d12"/>'
                f'<circle cx="{x-5}" cy="121" r="1.6" fill="#2b2520"/><circle cx="{x+5}" cy="121" r="1.6" fill="#2b2520"/></g>')
    def boy(x):
        return (f'<g class="dancer"><path d="M{x-15} 250 L{x-13} 185 Q{x} 177 {x+13} 185 L{x+15} 250 Z" fill="#f4ecd9"/>'
                f'<path d="M{x-13} 195 h26" stroke="#1d4e89" stroke-width="3"/>'
                f'<circle cx="{x}" cy="167" r="12" fill="{skin}"/><path d="M{x-8} 159 a8 5 0 0 1 16 0 Z" fill="#1d4e89"/>'
                f'<path d="M{x-12} 165 q-4 6 0 11" fill="none" stroke="#6b4a2b" stroke-width="2"/><path d="M{x+12} 165 q4 6 0 11" fill="none" stroke="#6b4a2b" stroke-width="2"/>'
                f'<circle cx="{x-4}" cy="167" r="1.4" fill="#2b2520"/><circle cx="{x+4}" cy="167" r="1.4" fill="#2b2520"/>'
                f'<path d="M{x-4} 172 q4 3 8 0" fill="none" stroke="#8a4b3a" stroke-width="1.4"/></g>')
    def woman(x):
        return (f'<g><path d="M{x-20} 250 L{x-16} 160 Q{x} 150 {x+16} 160 L{x+20} 250 Z" fill="#2e4f7a"/>'
                f'<path d="M{x+14} 172 L{x+34} 160" stroke="#2e4f7a" stroke-width="8" stroke-linecap="round"/><circle cx="{x+36}" cy="158" r="5" fill="{skin}"/>'
                f'<path d="M{x-14} 172 L{x+6} 168" stroke="#2e4f7a" stroke-width="8" stroke-linecap="round"/>'
                f'<circle cx="{x}" cy="137" r="14" fill="{skin}"/>'
                f'<path d="M{x-17} 140 Q{x-18} 116 {x} 116 Q{x+18} 116 {x+17} 140 Q{x+10} 128 {x} 127 Q{x-10} 128 {x-17} 140 Z" fill="#7a2d4f"/>'
                f'<circle cx="{x-4}" cy="138" r="1.5" fill="#2b2520"/><circle cx="{x+4}" cy="138" r="1.5" fill="#2b2520"/>'
                f'<path d="M{x-4} 144 q4 3 8 0" fill="none" stroke="#8a4b3a" stroke-width="1.4"/></g>')
    o = ['<svg viewBox="0 0 520 270" role="img" aria-label="Illustration: a family in traditional Shabbat clothes singing and dancing around a Shabbat table with candles and challah">',
         '<defs><linearGradient id="sn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a36"/><stop offset="1" stop-color="#3a2f55"/></linearGradient>'
         '<radialGradient id="glow"><stop offset="0" stop-color="#ffe7a3" stop-opacity=".7"/><stop offset="1" stop-color="#ffe7a3" stop-opacity="0"/></radialGradient></defs>',
         '<rect width="520" height="270" fill="url(#sn)"/>',
         '<rect x="205" y="18" width="110" height="80" rx="6" fill="#0e1330" stroke="#8a7458" stroke-width="3"/><line x1="260" y1="18" x2="260" y2="98" stroke="#8a7458" stroke-width="3"/>',
         '<circle cx="232" cy="40" r="2" fill="#fff"/><circle cx="290" cy="34" r="2" fill="#fff"/><circle cx="278" cy="70" r="1.6" fill="#fff"/>',
         '<circle cx="230" cy="160" r="70" fill="url(#glow)"/>',
         '<rect y="250" width="520" height="20" fill="#5c3f2a"/>',
         woman(170),
         # table
         '<path d="M185 200 L345 200 L345 236 L185 236 Z" fill="#fbf5e6"/><rect x="195" y="236" width="8" height="16" fill="#5c3f2a"/><rect x="327" y="236" width="8" height="16" fill="#5c3f2a"/>',
         '<rect x="218" y="168" width="7" height="32" fill="#f4ecd9"/><rect x="238" y="168" width="7" height="32" fill="#f4ecd9"/>',
         '<path class="flame" d="M221.5 154 C227 162 226 168 221.5 169 C217 168 216 162 221.5 154 Z" fill="#f2c14e"/>',
         '<path class="flame" d="M241.5 154 C247 162 246 168 241.5 169 C237 168 236 162 241.5 154 Z" fill="#f2c14e"/>',
         '<ellipse cx="285" cy="192" rx="26" ry="9" fill="#c98b2b"/><path d="M262 190 q8 -8 16 0 q8 -8 16 0 q8 -8 14 0" fill="none" stroke="#9a6420" stroke-width="2"/>',
         '<path d="M318 172 h16 q0 14 -8 16 v6 h6 v4 h-16 v-4 h6 v-6 q-8 -2 -8 -16 Z" fill="#d4af37"/>',
         man_shtreimel(75), boy(400), man_hat(465),
         '</svg>']
    return "".join(o)


SHAB_HTML = """
<div id="shab" role="dialog" aria-label="Shabbat surprise">
  <div class="sbox">
    <h3>Shabbat Shalom!</h3>
    """ + _shab_scene() + """
    <p class="lyrics">Shabbos Kodesh, Shabbos, Shabbos Kodesh!</p>
    <div id="spotwrap"></div>
    <p class="spothint">If the song does not start by itself, press play.</p>
    <div class="sbtns"><button class="sclose" onclick="shabClose()">Back to the museum</button></div>
  </div>
</div>
"""

SHAB_JS = r"""
var typed='';
document.addEventListener('keydown',function(e){
  if(!e.key||e.key.length!==1)return;
  typed=(typed+e.key.toLowerCase()).slice(-12);
  if(typed.slice(-7)==='shabbat'){typed='';shabOpen();}
  else if(CHANUKAH.test(typed)){typed='';giftShow();}
  else if(/dreidel$|dreidl$/.test(typed)){typed='';eggShow('dreidel');}
  else if(/l'?e?chaim$|l'?e?hayim$|l'?e?chayim$/.test(typed)){typed='';eggShow('lchaim');}
  else if(/challah$|chala$|challa$|hallah$/.test(typed)){typed='';eggShow('challah');}
  else if(typed.slice(-3)==='jew'&&!document.getElementById('hava').classList.contains('open')){typed='';havaOpen();}
});
var SHAB_TRACK='0OxlXn2CmLsdTolLSzMQhF',spotApi=null,spotCtl=null,spotOpen=false;
// Spotify's player API lets the page press play for you (the browser may still refuse)
window.onSpotifyIframeApiReady=function(api){spotApi=api;};
(function(){var sc=document.createElement('script');sc.src='https://open.spotify.com/embed/iframe-api/v1';sc.async=true;document.body.appendChild(sc);})();
function spotStart(track,box){
  var w=document.getElementById(box||'spotwrap');w.innerHTML='<div id="spot"></div>';
  if(spotApi){
    spotApi.createController(document.getElementById('spot'),{uri:'spotify:track:'+track,width:'100%',height:152},function(c){
      spotCtl=c;c.addListener('ready',function(){if(spotOpen)c.play();});});
  }else{
    w.innerHTML='<iframe title="Song on Spotify" width="100%" height="152" frameborder="0" style="border-radius:12px;border:0" '+
      'allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" '+
      'src="https://open.spotify.com/embed/track/'+track+'?utm_source=generator&theme=0"></iframe>';
  }
}
function spotStop(box){spotOpen=false;if(spotCtl){try{spotCtl.destroy();}catch(e){}spotCtl=null;}document.getElementById(box||'spotwrap').innerHTML='';}
function shabOpen(){var b=document.getElementById('shab');b.classList.add('open','playing');spotOpen=true;spotStart(SHAB_TRACK);}
function shabClose(){document.getElementById('shab').classList.remove('open','playing');spotStop();}
"""


# ---------------------------------------------------------------------------
# Easter egg: type "jew" for Hava Nagila
# ---------------------------------------------------------------------------
def _hora_scene():
    import math
    skin = ["#e8c39e", "#d9a77c", "#f0cfa8", "#c98e62"]
    cloth = ["#1d4e89", "#a8322d", "#2e7d6b", "#b08d57", "#6b2d5c", "#e8762b", "#3b4a5a", "#7a4b2a"]
    n, cx, cy, rx, ry = 8, 260, 175, 165, 48
    pts = []
    for i in range(n):
        a = math.pi / 2 + i * 2 * math.pi / n
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a), i))
    o = ['<svg viewBox="0 0 520 270" role="img" aria-label="Illustration: people dancing the hora in a circle, holding hands, under festive lights">',
         '<defs><linearGradient id="hn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2650"/><stop offset="1" stop-color="#4a3a6a"/></linearGradient></defs>',
         '<rect width="520" height="270" fill="url(#hn)"/>',
         '<path d="M0 40 Q130 80 260 45 Q390 80 520 40" fill="none" stroke="#3b3027" stroke-width="1.5"/>']
    for k in range(13):
        x = 20 + k * 40; y = 40 + 22 * math.sin(k * math.pi / 6.5) ** 2
        o.append(f'<circle cx="{x}" cy="{y + 6:.0f}" r="5" fill="{["#f2c14e", "#e8762b", "#9cc7f0", "#f4ecd9"][k % 4]}"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy + 40}" rx="{rx + 40}" ry="{ry + 22}" fill="#2a2140"/>')
    # draw back dancers first, then front ones, with hands joined to the next dancer
    def dancer(x, y, i, scale):
        s = scale; c = cloth[i % len(cloth)]
        return (f'<g class="dancer{" b" if i % 2 else ""}">'
                f'<path d="M{x - 11 * s:.1f} {y:.1f} L{x - 8 * s:.1f} {y - 40 * s:.1f} Q{x:.1f} {y - 45 * s:.1f} {x + 8 * s:.1f} {y - 40 * s:.1f} L{x + 11 * s:.1f} {y:.1f} Z" fill="{c}"/>'
                f'<circle cx="{x:.1f}" cy="{y - 52 * s:.1f}" r="{9 * s:.1f}" fill="{skin[i % 4]}"/>'
                f'<path d="M{x - 9 * s:.1f} {y - 55 * s:.1f} a{9 * s:.1f} {6 * s:.1f} 0 0 1 {18 * s:.1f} 0 Z" fill="#2b2520"/></g>')
    order = sorted(pts, key=lambda p: p[1])
    sc = lambda y: 1.0 + .4 * (y - (cy - ry)) / (2 * ry)
    for x, y, i in order:
        nx, ny, _ = pts[(i + 1) % n]
        # joined hands, raised a little between neighbours
        y1 = y + 40 - 34 * sc(y); y2 = ny + 40 - 34 * sc(ny)
        o.append(f'<path d="M{x:.1f} {y1:.1f} Q{(x + nx) / 2:.1f} {min(y1, y2) - 14:.1f} {nx:.1f} {y2:.1f}" fill="none" stroke="#e8c39e" stroke-width="3" stroke-linecap="round"/>')
        o.append(dancer(x, y + 40, i, sc(y)))
    o.append('</svg>')
    return "".join(o)


def _hava_picture():
    # the picture is packed into the page itself, so nothing extra has to be uploaded
    import base64, os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hava-dancing.jpg")
    data = base64.b64encode(open(path, "rb").read()).decode()
    return f'<img class="havaimg" src="data:image/jpeg;base64,{data}" alt="Hasidic men in black coats and hats dancing together in a circle">'


HAVA_HTML = """
<div id="hava" class="eggpop" role="dialog" aria-label="Hava Nagila surprise">
  <div class="sbox">
    <h3>Hava Nagila!</h3>
    """ + _hava_picture() + """
    <p class="lyrics">Let us rejoice and be glad!</p>
    <div id="havawrap"></div>
    <p class="spothint">If the song does not start by itself, press play.</p>
    <div class="sbtns"><button class="sclose" onclick="havaClose()">Back to the museum</button></div>
  </div>
</div>
"""

HAVA_CSS = """
#hava{position:fixed;inset:0;background:rgba(12,16,40,.9);display:none;z-index:60;padding:12px;overflow:auto}
#hava.open{display:flex}
#hava.playing .dancer{animation:hop .38s ease-in-out infinite alternate}
#hava.playing .dancer.b{animation-delay:.19s}
.havaimg{width:100%;height:auto;display:block;border-radius:10px;margin:10px 0;image-rendering:auto}
#hava.playing .havaimg{animation:hop .38s ease-in-out infinite alternate}
"""

HAVA_JS = r"""
var HAVA_TRACK='2paEmQxAjUlfp9Q48TtyaR';
function havaOpen(){var b=document.getElementById('hava');b.classList.add('open','playing');spotOpen=true;spotStart(HAVA_TRACK,'havawrap');}
function havaClose(){document.getElementById('hava').classList.remove('open','playing');spotStop('havawrap');}
"""


# ---------------------------------------------------------------------------
# Easter egg: type any spelling of Chanukah for a gift full of gelt
# ---------------------------------------------------------------------------
GIFT_CSS = """
#gift{position:fixed;inset:0;background:rgba(12,16,40,.9);display:none;z-index:70;padding:12px;overflow:hidden}
#gift.open{display:flex}
#gift .sbox{position:relative}
.giftbtn{background:none;border:none;cursor:pointer;display:block;margin:6px auto;padding:0}
.giftbtn svg{width:220px;height:auto;display:block;margin:0 auto}
.giftbtn:hover .lid{transform:translateY(-6px) rotate(-3deg)}
.lid{transition:transform .2s;transform-box:fill-box;transform-origin:50% 100%}
#gift.boom .lid{transform:translate(60px,-260px) rotate(50deg);transition:transform .5s ease-out}
#gift.boom .giftbtn{animation:shake .08s linear 8}
@keyframes shake{0%{transform:translate(4px,-3px)}50%{transform:translate(-4px,3px)}100%{transform:translate(3px,2px)}}
.gelt{position:fixed;left:50%;top:50%;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff1b8,#f2c14e 45%,#b8862b);
  box-shadow:0 2px 4px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;color:#7a5418;font-size:18px;font-weight:bold;
  animation:fly 1.4s cubic-bezier(.15,.7,.4,1) forwards;z-index:80;pointer-events:none}
@keyframes fly{to{transform:translate(var(--dx),var(--dy)) rotate(var(--r));opacity:0}}
.flash{position:fixed;inset:0;background:#fff7d6;z-index:75;animation:flash .7s ease-out forwards;pointer-events:none}
@keyframes flash{from{opacity:.95}to{opacity:0}}
"""

GIFT_HTML = """
<div id="gift" role="dialog" aria-label="Chanukah surprise">
  <div class="sbox">
    <h3>Chag Chanukah Sameach!</h3>
    <p id="gifttext">Someone left you a Chanukah gift. Click it to open it!</p>
    <button class="giftbtn" onclick="giftOpenBox()" aria-label="Open the gift">
      <svg viewBox="0 0 200 190"><rect x="30" y="80" width="140" height="100" rx="6" fill="#1d4e89"/><rect x="90" y="80" width="20" height="100" fill="#f2c14e"/>
      <path d="M100 130 l14 24 h-28 z M100 146 l14 -24 h-28 z" fill="none" stroke="#f4ecd9" stroke-width="3"/>
      <g class="lid"><rect x="22" y="58" width="156" height="26" rx="5" fill="#2a64a8"/><rect x="90" y="58" width="20" height="26" fill="#f2c14e"/>
      <path d="M100 58 C80 30 58 40 72 56 Z M100 58 C120 30 142 40 128 56 Z" fill="#f2c14e" stroke="#b8862b" stroke-width="2"/></g></svg>
    </button>
  </div>
</div>
"""

GIFT_JS = r"""
// matches hanukkah, chanukah, hannukah, chanuka, hanukah, khanukah, ...
var CHANUKAH=/(ch|kh|h)a+n{1,2}u+k{1,2}a+h?$/;
var giftBusy=false;
function giftShow(){if(giftBusy)return;var g=document.getElementById('gift');g.classList.remove('boom');
  document.getElementById('gifttext').textContent='Someone left you a Chanukah gift. Click it to open it!';g.classList.add('open');}
function giftOpenBox(){
  if(giftBusy)return;giftBusy=true;var g=document.getElementById('gift');g.classList.add('boom');
  document.getElementById('gifttext').textContent='It is full of gelt!';
  setTimeout(function(){
    var f=document.createElement('div');f.className='flash';document.body.appendChild(f);
    for(var i=0;i<60;i++){var c=document.createElement('div');c.className='gelt';c.textContent='✡';
      var a=Math.random()*Math.PI*2,d=300+Math.random()*700;
      c.style.setProperty('--dx',Math.cos(a)*d+'px');c.style.setProperty('--dy',Math.sin(a)*d+'px');c.style.setProperty('--r',(Math.random()*720-360)+'deg');
      c.style.animationDelay=(Math.random()*.15)+'s';document.body.appendChild(c);}
    setTimeout(function(){document.querySelectorAll('.gelt,.flash').forEach(function(x){x.remove();});
      g.classList.remove('open','boom');giftBusy=false;go('outside');},1500);
  },650);
}
"""


# ---------------------------------------------------------------------------
# More easter eggs: type "dreidel", "lchaim" or "challah"
# ---------------------------------------------------------------------------
EGG_CSS = """
#egg{position:fixed;inset:0;background:rgba(12,16,40,.9);display:none;z-index:65;padding:12px;overflow:hidden}
#egg.open{display:flex}
#egg .sbox p{margin:6px 0}
#egg svg.big{width:100%;max-width:320px;height:auto;display:block;margin:8px auto}
.dreidel{transform-origin:50% 60%;transform-box:fill-box}
.dreidel.spin{animation:dspin 2.6s cubic-bezier(.2,.6,.3,1) forwards}
@keyframes dspin{0%{transform:rotate(0)}15%{transform:rotate(25deg)}30%{transform:rotate(-25deg)}45%{transform:rotate(18deg)}60%{transform:rotate(-14deg)}75%{transform:rotate(8deg)}90%{transform:rotate(-4deg)}100%{transform:rotate(0)}}
.dletter{font-size:3.4rem;color:#f2c14e;line-height:1;margin:4px 0;font-family:'Times New Roman',serif}
.glassL{animation:clinkL 1s ease-in-out 2 alternate}
.glassR{animation:clinkR 1s ease-in-out 2 alternate}
@keyframes clinkL{from{transform:translateX(-40px) rotate(-12deg)}to{transform:translateX(0) rotate(8deg)}}
@keyframes clinkR{from{transform:translateX(40px) rotate(12deg)}to{transform:translateX(0) rotate(-8deg)}}
.glassL,.glassR{transform-box:fill-box;transform-origin:50% 100%}
.conf{position:fixed;top:-20px;width:10px;height:14px;z-index:80;pointer-events:none;animation:fall linear forwards}
@keyframes fall{to{transform:translateY(110vh) rotate(720deg)}}
.knot{fill:#f0cf8e;stroke:#c9944a;stroke-width:2;opacity:0;animation:pop .35s ease-out forwards,bake 1.2s ease-in 3.2s forwards}
@keyframes pop{from{opacity:0}to{opacity:1}}
@keyframes bake{to{fill:#c27a2c;stroke:#8a4f1c}}
.seeds{opacity:0;animation:seeds .6s ease-out forwards}
@keyframes seeds{to{opacity:1}}
"""

EGG_HTML = """
<div id="egg" role="dialog" aria-label="Surprise">
  <div class="sbox"><div id="eggbody"></div>
    <div class="sbtns"><button id="eggagain" onclick="eggAgain()">Again!</button><button class="sclose" onclick="eggClose()">Back to the museum</button></div>
  </div>
</div>
"""

EGG_JS = r"""
var eggKind='';
function eggShow(kind){eggKind=kind;document.getElementById('egg').classList.add('open');eggAgain();}
function eggClose(){document.getElementById('egg').classList.remove('open');document.querySelectorAll('.conf').forEach(function(x){x.remove();});}
function eggAgain(){({dreidel:dreidel,lchaim:lchaim,challah:challah})[eggKind]();}
function tone(freqs,len,type,vol){try{var A=window.AudioContext||window.webkitAudioContext,a=new A(),t=a.currentTime;
  freqs.forEach(function(f,i){var o=a.createOscillator(),g=a.createGain(),s=t+i*len*.6;o.type=type||'sine';o.frequency.value=f;
  g.gain.setValueAtTime(vol||.2,s);g.gain.exponentialRampToValueAtTime(.001,s+len);o.connect(g);g.connect(a.destination);o.start(s);o.stop(s+len);});}catch(e){}}

var SIDES=[['נ','Nun','Nisht: nothing happens. Your turn is over.'],
           ['ג','Gimel','Gantz: you win the whole pot!'],
           ['ה','Hei','Halb: you win half the pot.'],
           ['ש','Shin','Shtel: put one in the pot.']];
function dreidel(){
  var b=document.getElementById('eggbody');
  b.innerHTML='<h3>Spin the Dreidel!</h3><svg class="big" viewBox="0 0 200 220"><g class="dreidel spin">'+
    '<rect x="95" y="10" width="10" height="34" rx="4" fill="#b8862b"/><path d="M45 44 H155 V140 L100 205 L45 140 Z" fill="#1d4e89" stroke="#f2c14e" stroke-width="4"/>'+
    '<path d="M155 44 L175 56 V150 L100 205 L155 140 Z" fill="#163d6b"/><text id="dface" x="100" y="120" text-anchor="middle" font-size="64" fill="#f2c14e" font-family="Times New Roman,serif">נ</text></g></svg>'+
    '<p class="dletter" id="dres">&nbsp;</p><p id="dtext">Spinning...</p><p style="font-size:.85rem;color:#c9c2b0">The four letters stand for <i>Nes Gadol Haya Sham</i>: "A great miracle happened there."</p>';
  var face=document.getElementById('dface'),i=0,spin=setInterval(function(){face.textContent=SIDES[i++%4][0];tone([300+Math.random()*200],.05,'triangle',.05);},110);
  setTimeout(function(){clearInterval(spin);var s=SIDES[Math.floor(Math.random()*4)];face.textContent=s[0];
    document.getElementById('dres').textContent=s[0]+'  '+s[1];document.getElementById('dtext').textContent=s[2];
    tone(s[1]==='Gimel'?[523,659,784,1047]:[440,554],.3,'triangle',.18);},2600);
}
function lchaim(){
  var b=document.getElementById('eggbody');
  b.innerHTML='<h3>L’Chaim! To Life!</h3><svg class="big" viewBox="0 0 220 180">'+
    '<g class="glassL"><path d="M60 40 H100 L94 100 Q80 112 66 100 Z" fill="#9b1d3a" opacity=".9"/><path d="M60 40 H100 L94 100 Q80 112 66 100 Z" fill="none" stroke="#e9f2f7" stroke-width="3"/><rect x="78" y="108" width="4" height="40" fill="#e9f2f7"/><rect x="62" y="146" width="36" height="5" rx="2" fill="#e9f2f7"/></g>'+
    '<g class="glassR"><path d="M120 40 H160 L154 100 Q140 112 126 100 Z" fill="#9b1d3a" opacity=".9"/><path d="M120 40 H160 L154 100 Q140 112 126 100 Z" fill="none" stroke="#e9f2f7" stroke-width="3"/><rect x="138" y="108" width="4" height="40" fill="#e9f2f7"/><rect x="122" y="146" width="36" height="5" rx="2" fill="#e9f2f7"/></g>'+
    '<g fill="#f2c14e"><path d="M110 20 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3 l8 -3 Z"/></g></svg>'+
    '<p>"L’chaim" means "to life." Jews say it when they raise a glass at happy moments like weddings and holidays.</p>';
  setTimeout(function(){tone([1568,2093],.6,'sine',.15);},1000);setTimeout(function(){tone([1568,2093],.6,'sine',.15);},3000);
  var cols=['#f2c14e','#1d4e89','#a8322d','#2e7d6b','#f4ecd9','#e8762b'];
  for(var i=0;i<90;i++){var c=document.createElement('div');c.className='conf';c.style.left=Math.random()*100+'vw';
    c.style.background=cols[i%cols.length];c.style.animationDuration=(2+Math.random()*2.5)+'s';c.style.animationDelay=(Math.random()*1.5)+'s';document.body.appendChild(c);}
  setTimeout(function(){document.querySelectorAll('.conf').forEach(function(x){x.remove();});},6500);
}
function challah(){
  var b=document.getElementById('eggbody'),parts='',seeds='',n=0;
  // a braided loaf: overlapping tilted pieces that pop in one by one, then bake golden
  for(var k=0;k<7;k++){var x=60+k*33,w=34-Math.abs(k-3)*3;
    parts+='<ellipse class="knot" cx="'+x+'" cy="92" rx="'+w+'" ry="'+(w*.62)+'" transform="rotate(-28 '+x+' 92)" style="animation-delay:'+(n++*.22)+'s"/>';
    parts+='<ellipse class="knot" cx="'+(x+16)+'" cy="100" rx="'+w+'" ry="'+(w*.62)+'" transform="rotate(28 '+(x+16)+' 100)" style="animation-delay:'+(n++*.22)+'s"/>';}
  for(var i=0;i<45;i++)seeds+='<ellipse cx="'+(45+Math.random()*235)+'" cy="'+(78+Math.random()*34)+'" rx="2.2" ry="1.2" fill="#fbf5e6"/>';
  b.innerHTML='<h3>Braiding the Challah</h3><svg class="big" viewBox="0 0 320 170"><ellipse cx="160" cy="140" rx="145" ry="14" fill="#5c3f2a"/>'+parts+
    '<g class="seeds" style="animation-delay:'+(n*.22+.9)+'s">'+seeds+'</g></svg>'+
    '<p>Challah is the braided bread eaten on Shabbat and holidays. Families say a blessing over two loaves, one for each portion of manna the Israelites got in the desert before Shabbat.</p>';
  setTimeout(function(){tone([523,659,784],.35,'triangle',.15);},(n*.22+1)*1000);
}
"""


def build():
    colors = ["#1d4e89", "#2e7d6b", "#b08d57", "#3b3b4f", "#7a4b2a"]
    doors = "".join(
        f'<button class="door" data-room="{r["id"]}" onclick="go(\'{r["id"]}\')">{DOOR.format(c=colors[i])}'
        f'<span class="dnum">{e(r["num"])}</span><span class="dtitle">{e(r["title"])}</span><span class="seen">&#10003; visited</span></button>'
        for i, r in enumerate(ROOMS))
    doors += (f'<button class="door" data-room="curator" onclick="go(\'curator\')">{DOOR.format(c="#6b2d5c")}'
              f'<span class="dnum">Curator Room</span><span class="dtitle">About This Museum</span><span class="seen">&#10003; visited</span></button>')
    rooms = "".join(build_room(r) for r in ROOMS)
    labels = {r["id"]: r["num"] for r in ROOMS}
    timeline = "".join(
        f'<div class="tl-item"><span class="tl-dot"></span><p class="tl-year">{e(y)}</p><p class="tl-text">{e(t)}</p>'
        f'<button class="link" onclick="go(\'{rid}\')">Visit {e(labels[rid])} &rarr;</button></div>'
        for y, t, rid in TIMELINE)
    stamps = "".join(
        f'<span class="stamp" data-stamp="{rid}">{e(lab)}</span>'
        for rid, lab in [(r["id"], r["num"].replace("Room ", "")) for r in ROOMS] + [("curator", "C")])
    credits = "".join(f'<li><a href="{e(photo_page(f))}" target="_blank" rel="noopener">{e(cap)}</a> ({e(cr)})</li>' for v in PHOTOS.values() for f, cap, cr in v)
    approved = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in APPROVED)

    outside_drawing = ""
    if SHOW_OUTSIDE_DRAWING:
        outside_drawing = (f'<div class="postcard">{SCENES["outside"][0]()}</div>'
                           f'<p class="cap">{e(SCENES["outside"][1])}</p>')

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The World That Was — Thessaloniki (Salonika), Greece</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:Georgia,'Times New Roman',serif;background:#f4efe3;color:#22303f;line-height:1.55}}
.slide{{display:none;min-height:100vh;padding:28px 22px 40px;max-width:980px;margin:0 auto;animation:fade .45s ease}}
.slide.active{{display:block}}
@keyframes fade{{from{{transform:translateY(8px)}}to{{transform:none}}}}
h1,h2,h3{{font-weight:normal;margin:0}}
.kicker{{text-transform:uppercase;letter-spacing:.18em;font-size:.78rem;color:#b08d57;margin:0 0 4px;font-family:Arial,sans-serif}}
/* Outside */
#outside{{text-align:center;background:linear-gradient(#cfe3f5,#f4efe3 70%);max-width:none}}
.hero-art{{width:100%;max-width:560px;display:block;margin:10px auto}}
#outside h1{{font-size:2.6rem;color:#1d4e89}}
#outside .sub{{font-size:1.3rem;margin:.3em 0 0}}
.plaque{{display:inline-block;margin:18px auto;padding:12px 22px;border:2px solid #b08d57;background:#fffaf0;font-style:italic}}
.btn{{font:inherit;font-size:1.1rem;padding:12px 28px;border:none;border-radius:30px;background:#1d4e89;color:#fff;cursor:pointer;box-shadow:0 3px 0 #123359}}
.btn:hover{{background:#24609f}}
/* Lobby */
#lobby h2{{font-size:2rem;color:#1d4e89;text-align:center}}
#lobby .intro{{text-align:center;max-width:640px;margin:8px auto 22px}}
.doors{{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:18px}}
.door{{background:#fffaf0;border:1px solid #e0d5bc;border-radius:12px;padding:14px 8px;cursor:pointer;font:inherit;color:inherit;transition:transform .2s,box-shadow .2s}}
.door:hover{{transform:translateY(-4px);box-shadow:0 8px 18px rgba(0,0,0,.12)}}
.door-svg{{width:70px;display:block;margin:0 auto 8px}}
.dnum{{display:block;font-family:Arial,sans-serif;font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:#b08d57}}
.dtitle{{display:block;font-size:1.05rem}}
.exit{{text-align:center;margin-top:24px}}
.seen{{display:none;font-family:Arial,sans-serif;font-size:.72rem;color:#2e7d6b;margin-top:4px}}
.door.visited .seen{{display:block}}
/* Scenes */
.scene{{width:100%;height:auto;display:block}}
.postcard{{max-width:760px;margin:14px auto;transform:rotate(-1.2deg);box-shadow:0 10px 28px rgba(60,40,20,.28);transition:transform .4s}}
.postcard:hover{{transform:rotate(0) scale(1.01)}}
.gallery{{margin:0 0 22px}}
.gallery .frame{{border:10px solid #6d4129;outline:2px solid #b08d57;outline-offset:-6px;box-shadow:0 8px 22px rgba(0,0,0,.22);background:#fbf5e6}}
.gallery figcaption,.cap{{font-size:.9rem;font-style:italic;color:#5c4632;margin-top:8px;text-align:center}}
.room.dark .gallery figcaption{{color:#c9c2b0}}
.tiles{{height:16px;margin:-28px -22px 22px;background:#1d4e89 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16'%3E%3Cpath d='M8 1 L10 6 L15 8 L10 10 L8 15 L6 10 L1 8 L6 6 Z' fill='%23f2c14e'/%3E%3C/svg%3E") repeat-x center}}
.room.dark .tiles{{background-color:#2a3040}}
/* Real photos */
.media{{margin:0 0 22px}}
.photos{{display:grid;gap:18px;margin-bottom:18px}}
.photos.n2{{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}}
.photo{{margin:0;background:#fbf5e6;padding:10px 10px 8px;box-shadow:0 8px 22px rgba(0,0,0,.22);border:1px solid #d8c8a4}}
.photo img{{width:100%;height:auto;display:block;filter:sepia(.15);border:1px solid #8a7458;max-height:520px;object-fit:contain;background:#efe6d0}}
.photo figcaption{{font-size:.9rem;font-style:italic;color:#5c4632;margin-top:6px;text-align:center}}
.credit{{display:block;font-style:normal;font-family:Arial,sans-serif;font-size:.7rem;color:#8a7458;margin-top:2px}}
.room.dark .photo{{background:#2a3040;border-color:#444b5e}}
.room.dark .photo figcaption{{color:#e9e2d0}}
.hero-photo{{max-width:620px;margin:14px auto 4px;transform:rotate(1deg)}}
.gallery.fallback{{display:none}}
.media.nophotos .gallery.fallback{{display:block}}
/* Timeline */
.timeline-wrap{{margin:34px 0 8px}}
.timeline-wrap h3{{text-align:center;color:#1d4e89;font-size:1.4rem}}
.timeline{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:22px 0;padding:18px 4px 10px}}
.tl-item{{position:relative;padding:22px 12px 6px;border-top:3px solid #b08d57}}
.tl-dot{{position:absolute;top:-9px;left:12px;width:15px;height:15px;border-radius:50%;background:#1d4e89;border:3px solid #f4efe3}}
.tl-year{{margin:0;font-size:1.1rem;color:#7a4b2a}}
.tl-text{{margin:.3em 0;font-size:.92rem}}
/* Passport */
.passport{{margin:26px auto 0;max-width:560px;background:#6b2d5c;color:#f4ecd9;border-radius:10px;padding:14px 18px;text-align:center}}
.passport h3{{font-size:1.15rem}}
.stamps{{display:flex;justify-content:center;gap:10px;margin:10px 0 4px;flex-wrap:wrap}}
.stamp{{width:46px;height:46px;border-radius:50%;border:2px dashed rgba(244,236,217,.45);display:flex;align-items:center;justify-content:center;font-family:Arial,sans-serif;font-weight:bold;color:rgba(244,236,217,.35)}}
.stamp.on{{border:3px double #f2c14e;color:#f2c14e;transform:rotate(-12deg);background:rgba(242,193,78,.12)}}
/* Candles */
.candles{{display:flex;flex-wrap:wrap;gap:12px;min-height:56px;margin:10px 0}}
.mc{{width:10px;height:30px;background:#e9e2d0;position:relative;margin-top:16px;border-radius:2px}}
.mc::before{{content:"";position:absolute;left:1px;top:-16px;width:8px;height:14px;border-radius:50% 50% 45% 45%;background:radial-gradient(#fff3c4,#f2c14e 55%,#e8762b);animation:flick 1.6s infinite alternate}}
@keyframes flick{{from{{transform:scale(1) rotate(-2deg)}}to{{transform:scale(1.12) rotate(2deg)}}}}
.btn.small{{font-size:1rem;padding:8px 20px;background:#f2c14e;color:#1f2430;box-shadow:0 3px 0 #b8902f}}
.link{{background:none;border:none;color:#1d4e89;text-decoration:underline;cursor:pointer;font:inherit}}
/* Rooms */
.room-head{{display:flex;gap:18px;align-items:center;border-bottom:2px solid #b08d57;padding-bottom:14px;margin-bottom:20px;flex-wrap:wrap}}
.room-art{{width:150px;flex:none}}
.room h2{{font-size:2rem;color:#1d4e89}}
.tag{{margin:4px 0 0;font-style:italic}}
.exhibits{{display:grid;gap:16px}}
.exhibit{{background:#fffaf0;border-left:5px solid #1d4e89;padding:14px 18px;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.exhibit h3{{font-size:1.2rem;color:#7a4b2a;margin-bottom:4px}}
.exhibit p{{margin:.3em 0}}
.reflect{{border-left-color:#b08d57;background:#fbf3de}}
.src{{font-family:Arial,sans-serif;font-size:.78rem;color:#5b6876;word-break:break-all}}
.src a{{color:#1d4e89}}
.back{{margin-top:24px;font:inherit;padding:10px 22px;border-radius:24px;border:2px solid #1d4e89;background:#fff;color:#1d4e89;cursor:pointer}}
.back:hover{{background:#1d4e89;color:#fff}}
/* Dark memorial room */
.room.dark{{background:#1f2430;color:#e9e2d0;max-width:none}}
.room.dark > *{{max-width:936px;margin-left:auto;margin-right:auto}}
.room.dark h2{{color:#f2c14e}}
.room.dark .exhibit{{background:#2a3040;border-left-color:#f2c14e;color:#e9e2d0}}
.room.dark .exhibit h3{{color:#f2c14e}}
.room.dark .src,.room.dark .src a{{color:#c9c2b0}}
.room.dark .back{{background:transparent;color:#f2c14e;border-color:#f2c14e;display:block}}
{GAME_CSS}
{SHAB_CSS}
{HAVA_CSS}
{GIFT_CSS}
{EGG_CSS}
/* Curator */
#curator ul{{padding-left:1.2em}}
#curator li{{margin:4px 0}}
#curator a{{color:#1d4e89}}
</style></head><body>

<section class="slide active" id="outside">
  <p class="kicker">A Virtual Museum</p>
  <h1>The World That Was</h1>
  <p class="sub">Thessaloniki (Salonika), Greece</p>
  <div class="hero-photo">{photos_html('outside')}</div>
  {outside_drawing}
  <div class="plaque">A civilization, not a number.</div><br>
  <p>Curated by <strong>{e(CURATOR_NAME)}</strong></p>
  <button class="btn" onclick="go('lobby')">Enter the Museum &rarr;</button> </section>

<section class="slide" id="lobby">
  <p class="kicker" style="text-align:center">Lobby</p>
  <h2>Welcome to the Museum</h2>
  <p class="intro">This museum tells the story of the Jewish community of Thessaloniki — before the war, during the war, and after. Choose a door to enter a room.</p>
  <div class="doors">{doors}</div>
  <div class="passport"><h3>Visitor's Passport</h3><p style="margin:.2em 0">Collect a stamp in every room.</p>
    <div class="stamps">{stamps}</div><p id="passText" style="margin:0;font-size:.9rem">0 of 6 rooms visited</p>
    <button id="bonus" class="bonus" hidden onclick="gameOpen()">You found a secret! Play the bonus game</button></div>
  <div class="timeline-wrap"><h3>Timeline</h3><div class="timeline">{timeline} </div></div>
  <p class="exit"><button class="link" onclick="go('outside')">&larr; Back Outside</button></p>
</section>
{rooms}

<section class="slide room" id="curator">
  <div class="room-head">{ART['museum']}<div><p class="kicker">Curator Room</p> <h2>About This Museum</h2></div></div>
  <div class="exhibits">
    <div class="exhibit"><h3>Curator</h3><p>This museum was curated by <strong>{e(CURATOR_NAME)}</strong>.</p></div>
    <div class="exhibit"><h3>Built With AI</h3><p>This museum was built with {e(AI_USED)}.</p><p>{e(CURATOR_PARAGRAPH)}</p></div>
    <div class="exhibit"><h3>Approved Websites</h3><ul>{approved}</ul></div>
    <div class="exhibit"><h3>Image Credits</h3><p>Historical photos are from Wikimedia Commons. Click any photo to see its source page.</p><ul>{credits}</ul>
    <p>The drawings in this museum are illustrations made for the museum, not real photos.</p></div>
    <div class="exhibit"><h3>Psst&hellip;</h3><p>This museum has hidden secrets. Visit every room, and try typing some Jewish words on your keyboard.</p></div>
  </div>
  <button class="back" onclick="go('lobby')">&larr; Back to Lobby</button> </section>

{GAME_HTML}
{SHAB_HTML}
{HAVA_HTML}
{GIFT_HTML}
{EGG_HTML}
<script>
function imgFail(img){{
  var fig=img.closest('.photo'); var media=img.closest('.media')||img.closest('.hero-photo');
  fig.style.display='none';

if(media&&!media.querySelector('.photo:not([style*="none"])'))media.classList.add('nophotos');
}}
var visited={{}};
function go(id){{
  document.querySelectorAll('.slide').forEach(function(s) {{s.classList.remove('active')}});
  document.getElementById(id).classList.add('active');
  window.scrollTo(0,0);
  if(id.indexOf('room')===0||id==='curator') {{visited[id]=true;updatePassport();}}
}}
function updatePassport(){{
  var n=0;
  document.querySelectorAll('.stamp').forEach(function(s) {{if(visited[s.dataset.stamp]){{s.classList.add('on');n++;}}}});
  document.querySelectorAll('.door').forEach(function(d) {{if(visited[d.dataset.room])d.classList.add('visited');}});
  document.getElementById('passText').textContent = n===6 ? 'Passport complete! Thank you for visiting.' : n+' of 6 rooms visited';
  if(n===6)allVisited();
}}
var lit=0;
function lightCandle(){{
  if(lit>=60)return;
  lit++;
  var c=document.createElement('span');c.className='mc';
  document.getElementById('candles').appendChild(c);
  document.getElementById('candleCount').textContent = lit===1 ? '1 candle lit' : lit+' candles lit';
}}
{GAME_JS}
{SHAB_JS}
{HAVA_JS}
{GIFT_JS}
{EGG_JS}
</script>
</body></html>"""

if __name__ == "__main__":
    with open("museum.html", "w", encoding="utf-8") as f:
        f.write(build())
    print("Built museum.html")
