"""Everything about this site that differs between the channels. build_index.py (the shared kit) reads it."""

C = {
    "name": "Equation Alive",
    "domain": "https://equationalive.com",
    "channel": "https://www.youtube.com/@EquationAlive",
    "tagline": "Equations, drawn to life.",
    "one": "equation", "anchor": "equations",           # what a page is: "equation" / "equations" (#equations on the home page)
    "logo": "logo.png", "wordmark": "logo-game.png",
    "hero": None,                                       # no hero drawing yet: a plain button
    "hero_note": "Pick an equation: put its pieces together, press Run and watch why it is true.",
    "search_hint": "Search: triangle, circle, pi…",
    "list_name": "Math, drawn to life: interactive equations",
    "home_title": "Math Animated: Build Equations and Watch Why They Work | Equation Alive",
    "home_desc": "Why is a² + b² = c²? Where does pi come from? Put each equation together piece by piece, press Run and watch it prove itself.",
    "og_title": "Equation Alive: equations, drawn to life",
    "og_desc": "Put an equation together, press Run and watch why it is true, with narrated animated videos.",
}

# Filter groups, in the order the chips show (the nav shows the first three). Add a new group here and tag pages with it.
CATEGORIES = [("geometry", "Geometry"), ("algebra", "Algebra"), ("numbers", "Numbers"), ("calculus", "Calculus"),
              ("chance", "Probability"), ("other", "Other")]
CATEGORY = {
    "pythagorean-theorem": "geometry",
    "circle-area": "geometry",
    "tree-height": "geometry",
    "tiles-no-gaps": "geometry",
    "biggest-field": "geometry",
    "pole-in-box": "geometry",
    "fair-well": "geometry",
    "fetch-water": "geometry",
    "count-dots": "geometry",
    "missing-corner": "geometry",
    "one-turn": "geometry",
    "best-seat": "geometry",
    "least-road": "geometry",
    "balance-point": "geometry",
    "ant-way": "geometry",
    "more-paint": "geometry",
    "cones-cup": "geometry",
    "museum-guards": "geometry",
    "round-covers": "geometry",
    "sail-cloth": "geometry",
    "seven-bridges": "geometry",
    "log-pile": "algebra",
    "ladder-cat": "geometry",
    "round-trips": "geometry",
    "picnic-spot": "geometry",
    "coin-ring": "geometry",
    "garden-middles": "geometry",
    "orange-peel": "geometry",
}

# YouTube publish time (GMT+6, the channel's Studio time): "<video ID>": "YYYY-MM-DDTHH:MM".
RELEASES = {
    "wcStzAGOqU4": "2026-12-29T01:08",   # pythagorean-theorem
    "TzpddFSMSAY": "2026-12-29T01:10",   # circle-area
    "qc9LAQfqsDg": "2026-12-29T01:12",   # tree-height
    "caxQph0FUDY": "2026-12-29T01:13",   # tiles-no-gaps
    "qJKsDqikMtg": "2026-12-29T01:15",   # biggest-field
    "HFZQpElUgpE": "2026-12-29T01:17",   # pole-in-box
    "mE-fMkPSbSI": "2026-12-29T19:42",   # fair-well
    "OFQ2YWU19Q8": "2026-12-29T19:42",   # fetch-water
    "rUy1uyNWCcE": "2026-12-29T19:42",   # count-dots
    "TmU2l7BzN8I": "2026-12-30T10:51",   # missing-corner
    "rvzMNvfGgZg": "2026-12-30T10:51",   # one-turn
    "rkmmvAGhAOk": "2026-12-30T10:51",   # best-seat
    "mPWwufs81bM": "2026-12-30T10:51",   # least-road
    "7rbhobzcAtg": "2026-12-30T10:51",   # balance-point
    "lw3GKHuvk8o": "2026-12-30T10:51",   # ant-way
    "t3zuQsPx8GU": "2026-12-30T10:51",   # more-paint
    "fkOs9RzuUyA": "2026-12-30T10:51",   # cones-cup
    "UzYPP4koqS4": "2026-12-30T10:51",   # museum-guards
    "9wE7VtymIkc": "2026-12-30T10:51",   # round-covers
    "Q9XNYfbYIV4": "2027-01-02T14:10",   # sail-cloth
    "Pqlp60I0l0s": "2027-01-02T14:10",   # seven-bridges
    "Ie8kfAaoe1s": "2027-01-02T14:10",   # log-pile
    "kZvQHcOQY0o": "2027-01-02T14:10",   # ladder-cat
    "zlcd7hkg6-Q": "2027-01-02T14:10",   # round-trips
    "skt1NPJ13Zs": "2027-01-02T14:10",   # picnic-spot
    "ov017v9lGZs": "2027-01-02T14:10",   # coin-ring
    "WKB55jqwPYo": "2027-01-02T14:10",   # garden-middles
    "HB3dxFImXVM": "2027-01-02T14:10",   # orange-peel
}
