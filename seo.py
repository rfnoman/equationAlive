"""Search text per page. DESC: slug -> meta description (hook first, under 160 characters, the words people search).
LONG: long-video YouTube ID -> its title. FULL: chapter-Short page slug -> its long video's ID."""

DESC = {
    "pythagorean-theorem": "Around the park, or straight across? Put four triangles in a square, press Run and watch why a² + b² = c² for every right triangle.",
    "circle-area": "One 30 cm pizza or two 20 cm ones? Set a circle's slices side by side, press Run and watch why its area is π r squared.",
    "tree-height": "How tall is a tree you can't climb? Build two shadow triangles, press Run, then move the sun: the answer stays 6 metres.",
    "tiles-no-gaps": "Why do hexagons fit together and pentagons don't? Fit the tiles round one point, press Run, then try any shape from 3 to 12 sides.",
    "biggest-field": "Same 20 metres of fence: which rectangle is biggest? Build it tile by tile, press Run and watch why the square always wins.",
    "pole-in-box": "Will a 13 metre pole fit in a 12 metre truck? Build the box, press Run and watch the Pythagorean theorem work in 3D.",
    "fair-well": "Where is a place equally far from three houses? Cross two fair lines, press Run, then drag the houses and watch the well follow.",
    "fetch-water": "To the river, then home: where should Tim stop? Build the mirror house, press Run, then drag the stop and try to beat 100 metres.",
    "count-dots": "How big is a field with crooked sides? Count its dots, press Run, then drag the corners: Pick's theorem works every time.",
    "missing-corner": "Two corners are 50° and 60°. What was the third? Fit three copies of a triangle, press Run, then drag the tip: it's always 180°.",
    "one-turn": "A wheel is 1 metre tall. How far does it roll in one turn? Lay out its edge, press Run, then roll the wheel yourself and meet pi.",
    "best-seat": "Which seat in a round row gets the widest view of the stage? Build the lines of sight, press Run, then slide the seat and see.",
    "least-road": "Three villages, as little road as possible. Lay the roads in one straight chain, press Run, then drag the crossing and try to beat 130 metres.",
    "balance-point": "Can you carry a triangle on one finger? Lay the three middle lines, press Run, then drag the corners and watch the balance point.",
    "ant-way": "An ant on a box wants a crumb at the far corner. Unfold the box, press Run, then drag the crossing and try to beat 10 centimetres.",
    "more-paint": "Twice as tall, so twice the paint? Cover one side with small squares, press Run, then change the size and count paint and blocks.",
    "cones-cup": "A cone as wide and as tall as the cup: how many fill it? Build a cube from 3 pyramids, press Run, then move the slice up and down.",
    "museum-guards": "9 corners and a lot of walls: how many guards can see it all? Place three guards, press Run, then move them and light every room.",
    "round-covers": "A square cover can fall into its hole, a round one can't. Put three shapes between bars, press Run, then turn them and watch the bars.",
    "sail-cloth": "Same width, same height, different tip: which sail needs more cloth? Fill both boxes, press Run, then slide the tip and see.",
    "seven-bridges": "Can you cross all 7 bridges in one walk, each only once? Build them, press Run, then try your own walk, with 7 bridges or with 8.",
    "log-pile": "Count a pile of logs without counting. Put the rows in place, press Run to fit in an upside-down twin, then pull the pile to any height.",
    "ladder-cat": "A cat sits on the middle step of a sliding ladder. Build it, press Run, then pull the ladder's foot: the cat rides along a quarter circle.",
    "round-trips": "Walk once round a lawn with three corners. How much do you turn? Fit the turns, press Run, then shrink the lawn: they always make 360°.",
    "picnic-spot": "A park has three equal sides. From which spot is the walk to all three sides shortest? Fit the triangles, press Run, then move the blanket.",
    "coin-ring": "How many coins fit round one of the same size, if they all touch it? Push them in, press Run and see why, then make the middle coin bigger.",
    "garden-middles": "Tie a rope round the middles of a wonky field's four sides. What shape does it make? Put it together, press Run, then pull any corner.",
    "orange-peel": "Draw round an orange and fill the circle with its peel. How many circles can you fill? Put it together, press Run, then change the size.",
}

LONG = {
}

FULL = {
}
