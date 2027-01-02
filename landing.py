"""The home page of equationalive.com: the game's landing. build_index.py (shared kit) picks this file up when it exists.
Pictures in assets/landing/: town.webp is filmed in the game's town (camera in brand/site-hero.json, sky cut out)."""
from html import escape as e
from site_data import C

LOOK = "game.css"
PAPER = "#C9ECFF"
URLS = ["play/"]                                  # also in the sitemap

# The first world's places, in the journey's order (game/src/journey.ts): name, its question, the page's slug.
# This repo is public: until a place's Short is out only its name is here, over big pixels (locked-N.webp). When it comes out, fill in
# its question and slug from brand/site-places/places.md (channel folder) and copy place-N.webp to assets/landing/.
PLACES = [("Triangles", "Which way is shorter?", "pythagorean-theorem"), ("Circles", "One big pizza or two small?", "circle-area"),
          ("Shadows", "How tall is that tree?", "tree-height"), ("Tiles", "Which tiles leave no gaps?", "tiles-no-gaps"),
          ("Fences", "Same fence, biggest field?", "biggest-field"), ("Boxes", "Will the pole fit in the box?", "pole-in-box")]
# Places added to World 1 later (52 to 57), once their Short is out: number, name, question, slug.
PLACES1 = [(52, "Ladders", "The ladder slides: where does the cat go?", "ladder-cat"),
           (53, "Round trips", "Once round the lawn: how much do you turn?", "round-trips"),
           (54, "Picnics", "Where is the best picnic spot?", "picnic-spot"),
           (55, "Coins", "How many coins fit round one?", "coin-ring"),
           (56, "Middles", "Can any field hold this garden?", "garden-middles"),
           (57, "Oranges", "How much peel is on an orange?", "orange-peel")]
# World 2 lists only its open places: number in the journey, name, question, slug. The others are only counted ("12 more").
PLACES2 = [(7, "The sign", "What was the missing corner?", "missing-corner"),
           (8, "Sails", "Which sail needs more cloth?", "sail-cloth"),
           (9, "The wheel", "How far does one turn go?", "one-turn"),
           (10, "The theatre", "Which seat sees the stage best?", "best-seat"),
           (11, "The well", "Where is it fair for all three?", "fair-well"),
           (12, "The river", "Which way is shortest?", "fetch-water"),
           (13, "Roads", "How do you join 3 villages with the least road?", "least-road"),
           (14, "Balancing", "Where does a triangle balance?", "balance-point"),
           (15, "The ant", "What is the ant’s shortest way?", "ant-way"),
           (16, "Paint", "Twice as tall: how much more paint?", "more-paint"),
           (17, "Cups", "How many cones fill the cup?", "cones-cup"),
           (18, "Dots", "How big is this field?", "count-dots"),
           (19, "Guards", "How many guards does a museum need?", "museum-guards"),
           (20, "Bridges", "Can you cross every bridge once?", "seven-bridges"),
           (21, "Covers", "Why are manhole covers round?", "round-covers")]
# World 3 (022 to 027), the same way.
PLACES3 = [(22, "Adding up", "How many logs are in the pile?", "log-pile")]
VILLAGE = 15                                      # places in Shape Village (game/plan.md, 007 to 021)
MEADOW = 6                                        # places in Number Meadow (022 to 027)
WORLDS = ["Number Meadow", "Algebra Town", "Trig Harbour", "Probability Fair", "Calculus River"]
STEPS = [("walk", "Walk", "Take Tim round the town. Yellow arrows show the way to the next puzzle.", "Tim walking down a street, following yellow arrows"),
         ("watch", "Watch", "A one-minute video shows Tim's problem, and why the math solves it.", "A video of Tim in his street, with a play button"),
         ("try", "Try it", "Slide, stretch and turn the shapes yourself. Win three stars at every place.", "Three shapes to move: a red square, a gold circle and a green triangle")]


LOCK = ('<svg class="lock" viewBox="0 0 11 12" aria-hidden="true" shape-rendering="crispEdges"><path fill="#14142B" d="M3 0h5v1h1v1h1v3h1v7H0V5h1V2h1V1h1z"/>'
        '<path fill="#FCFCFC" d="M4 1h3v1h1v3H3V2h1z"/><path fill="#14142B" d="M4 2h3v3H4z"/><path fill="#FCC83C" d="M1 6h9v5H1z"/><path fill="#14142B" d="M5 7h1v3H5z"/></svg>')


def shot(i, alt):
    """a card's picture: filmed in the town; Watch gets a play button, Try it is drawn"""
    if i == "try":
        return (f'<svg class="shot" viewBox="0 0 72 54" role="img" aria-label="{e(alt)}"><path fill="#6CCB4A" d="M0 0h72v54H0z"/><path fill="#8CDC5C" d="M0 0h18v18H0zM36 0h18v18H36zM18 18h18v18H18zM54 18h18v18H54zM0 36h18v18H0zM36 36h18v18H36z"/>'
                '<g stroke="#14142B" stroke-width="1.2" stroke-linejoin="round"><path fill="#1F9D4C" d="M8 42h18L8 24z"/><circle fill="#D4A017" cx="52" cy="37" r="9"/><path fill="#E63027" d="M28 9h17v17H28z"/>'
                '<path fill="#FCFCFC" d="M40 20l10 4-4 1.6 3 4-2.4 1.6-2.8-4-2.8 3z"/></g></svg>')
    img = f'<img src="assets/landing/{i}.webp" alt="{e(alt)}" width="720" height="540" loading="lazy">'
    return f'<span class="shot">{img}<i aria-hidden="true"></i></span>' if i == "watch" else img


def play(root, cls="", label="Play"):
    """#go: a player who has already named a world goes straight in (game/src/main.ts)."""
    return f'<a class="px-btn {cls}" href="{root}play/#go"><i aria-hidden="true"></i>{label}</a>'


def nav(root):
    return (f'<!--nav--><nav class="bar" aria-label="Site"><a class="me" href="{root or "./"}"><img src="{root}assets/{C["logo"]}" alt="" width="40" height="40">'
            f'<span>{C["name"]}</span></a><a class="lnk" href="{root}#how">How to play</a><a class="lnk" href="{root}#places">Places</a>'
            f'<a class="lnk" href="{C["channel"]}" target="_blank" rel="noopener">YouTube</a>{play(root, "small")}</nav><!--/nav-->')


def cloud(k):
    """a pixel cloud, as on the covers (tools/remotion/src/Pixel.tsx)"""
    return (f'<svg class="cloud c{k}" viewBox="0 0 16 6" aria-hidden="true" shape-rendering="crispEdges"><path fill="#fff" d="M6 0h4v1h3v1h1v1h1v1h1v1H0V4h1V3h1V2h1V1h3z"/><path fill="#9CD4F4" d="M1 5h14v1H1z"/></svg>')


def body(pages, released, catalog):
    out_now = {p["slug"] for p in pages if released(p["date"])}
    steps = "".join(f'<li class="card3">{shot(i, alt)}<h3>{t}</h3><p>{e(x)}</p></li>' for i, t, x, alt in STEPS)

    def place(n, name, ask, slug):
        if slug in out_now:
            return (f'<li><a class="lvl open" href="{slug}/"><span class="pic"><img src="assets/landing/place-{n}.webp" alt="" width="640" height="467" loading="lazy"><b class="num">{n}</b></span>'
                    f'<span class="txt"><b>{name}</b><span>{e(ask)}</span><em>Open</em></span></a></li>')
        return (f'<li><div class="lvl"><span class="pic"><img src="assets/landing/locked-{n}.webp" alt="" width="560" height="400" loading="lazy">{LOCK}<b class="num">{n}</b></span>'
                f'<span class="txt"><b>{name}</b><em>Coming soon</em></span></div></li>')
    count1 = ("Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve")[sum(p[3] in out_now for p in PLACES1)]

    def world(k, name, places, total):
        """a later world: nothing until its first place is open"""
        here = [p for p in places if p[3] in out_now]
        more = total - len(here)
        lead = f"New places open here all the time: {len(here)} so far, {more} more on the way." if more else f"All {total} places are open. Each one opens with its video."
        return (f'<h2 class="w2">World {k}: {name}</h2>\n  <p class="lead">{lead}</p>\n  <ol class="levels">{"".join(place(*p) for p in here)}</ol>\n  ') if here else ""
    later = world(2, "Shape Village", PLACES2, VILLAGE) + world(3, "Number Meadow", PLACES3, MEADOW)
    opened = any(p[3] in out_now for p in PLACES3)
    return f"""<main class="land">
<section class="start">
  <div class="sky">{"".join(cloud(k) for k in range(1, 6))}</div>
  <img class="town" src="assets/landing/town.webp" alt="" width="2560" height="1440" fetchpriority="high">
  <div class="logo-box">
    <h1><img src="assets/{C["wordmark"]}" alt="{C["name"]}" width="1416" height="528"></h1>
    <p>Walk Tim's town. Solve its puzzles. See why math works.</p>
    {play("", "big", "Start playing")}
    <small>Free. No sign-up. Works on phones and computers.</small>
  </div>
</section>

<section class="band how" id="how">
  <h2>How to play</h2>
  <ol class="three">{steps}</ol>
</section>

<section class="band places" id="places">
  <h2>World 1: Geometry Park</h2>
  <p class="lead">{count1} places, {count1.lower()} real problems. Each one opens with its video.</p>
  <ol class="levels">{"".join(place(n + 1, *p) for n, p in enumerate(PLACES))}{"".join(place(*p) for p in PLACES1 if p[3] in out_now)}</ol>
  {later}<h3 class="next">Next worlds</h3>
  <ul class="worlds">{"".join(f"<li><b>{k + 3}</b>{w}</li>" for k, w in enumerate(WORLDS) if k or not opened)}</ul>
</section>
{catalog if pages else ""}
<section class="band last">
  <h2>Tim is waiting at Home</h2>
  {play("", "big", "Start playing")}
</section>
</main>
<script>addEventListener("keydown", (e) => {{ if (e.key === "Enter" && (e.target === document.body || e.target === document.documentElement)) location.href = "play/#go"; }});</script>
"""
