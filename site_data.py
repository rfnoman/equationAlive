"""Everything about this site that differs between the channels. build_index.py (the shared kit) reads it."""

C = {
    "name": "Equation Alive",
    "domain": "https://equationalive.com",
    "channel": "https://www.youtube.com/@EquationAlive",
    "tagline": "Equations, drawn to life.",
    "one": "equation", "anchor": "equations",           # what a page is: "equation" / "equations" (#equations on the home page)
    "logo": "logo.png", "wordmark": "logo-sketch.png",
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
}

# YouTube publish time (GMT+6, the channel's Studio time): "<video ID>": "YYYY-MM-DDTHH:MM".
RELEASES = {
}
