// Written by build_index.py: do not edit by hand.
// Each page opens at its YouTube release time (GMT+6). Before that the page and its files answer 404,
// except poster.jpg, which the home page shows blurred.
const RELEASE = {
 "ant-way": "2026-12-30T10:51:00+06:00",
 "balance-point": "2026-12-30T10:51:00+06:00",
 "best-seat": "2026-12-30T10:51:00+06:00",
 "biggest-field": "2026-12-29T01:15:00+06:00",
 "circle-area": "2026-12-29T01:10:00+06:00",
 "coin-ring": "2027-01-02T14:10:00+06:00",
 "cones-cup": "2026-12-30T10:51:00+06:00",
 "count-dots": "2026-12-29T19:42:00+06:00",
 "fair-well": "2026-12-29T19:42:00+06:00",
 "fetch-water": "2026-12-29T19:42:00+06:00",
 "garden-middles": "2027-01-02T14:10:00+06:00",
 "ladder-cat": "2027-01-02T14:10:00+06:00",
 "least-road": "2026-12-30T10:51:00+06:00",
 "log-pile": "2027-01-02T14:10:00+06:00",
 "missing-corner": "2026-12-30T10:51:00+06:00",
 "more-paint": "2026-12-30T10:51:00+06:00",
 "museum-guards": "2026-12-30T10:51:00+06:00",
 "one-turn": "2026-12-30T10:51:00+06:00",
 "orange-peel": "2027-01-02T14:10:00+06:00",
 "picnic-spot": "2027-01-02T14:10:00+06:00",
 "pole-in-box": "2026-12-29T01:17:00+06:00",
 "pythagorean-theorem": "2026-12-29T01:08:00+06:00",
 "round-covers": "2026-12-30T10:51:00+06:00",
 "round-trips": "2027-01-02T14:10:00+06:00",
 "sail-cloth": "2027-01-02T14:10:00+06:00",
 "seven-bridges": "2027-01-02T14:10:00+06:00",
 "tiles-no-gaps": "2026-12-29T01:13:00+06:00",
 "tree-height": "2026-12-29T01:12:00+06:00"
};
const TITLE = {"ant-way": "What’s the Ant’s Shortest Way?", "balance-point": "Where Does a Triangle Balance?", "best-seat": "Which Seat Sees the Stage Best?", "biggest-field": "Same Fence, Biggest Field?", "circle-area": "One Big Pizza or Two Small?", "coin-ring": "How Many Coins Fit Round One?", "cones-cup": "How Many Cones Fill the Cup?", "count-dots": "How Big Is This Field? Count the Dots!", "fair-well": "Where Should the Well Go?", "fetch-water": "Fetch Water: Which Way Is Shortest?", "garden-middles": "Can Any Field Hold This Garden?", "ladder-cat": "Ladder Slides: Where Does the Cat Go?", "least-road": "Join 3 Villages With the Least Road", "log-pile": "How Many Logs in the Pile?", "missing-corner": "What Was the Missing Corner?", "more-paint": "Twice as Tall: How Much More Paint?", "museum-guards": "How Many Guards Does a Museum Need?", "one-turn": "How Far Does One Turn Go?", "orange-peel": "How Much Peel Is on an Orange?", "picnic-spot": "Where Is the Best Picnic Spot?", "pole-in-box": "Will the Pole Fit in the Box?", "pythagorean-theorem": "Which Way Is Shorter?", "round-covers": "Why Are Manhole Covers Round?", "round-trips": "How Much Do You Turn?", "sail-cloth": "Which Sail Needs More Cloth?", "seven-bridges": "Can You Cross Every Bridge Once?", "tiles-no-gaps": "Which Tiles Leave No Gaps?", "tree-height": "How Tall Is That Tree?"};

function closedPage(slug, t) {
  const day = new Date(t).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric', timeZone: 'Asia/Dhaka' });
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Coming soon | Equation Alive</title><link rel="icon" href="/assets/logo.png">
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;color:#000;
background:#C9ECFF}
main{text-align:center;padding:24px;max-width:560px}img{width:64px}h1{font-size:40px;margin:12px 0 8px}p{font-size:20px;line-height:1.4}
a{display:inline-block;margin-top:12px;padding:12px 20px;border:2px solid #000;border-radius:10px;color:#000;font-weight:700;text-decoration:none}</style></head>
<body><main><img src="/assets/logo.png" alt=""><h1>Not out yet</h1><p>${TITLE[slug] || 'This equation'} comes out on ${day}. Come back then to build it and run it.</p>
<a href="/#equations">See the equations that are out</a></main></body></html>`;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const m = url.pathname.match(/^\/([a-z0-9-]+)(\/|$)/);
    if (m && RELEASE[m[1]] && Date.now() < Date.parse(RELEASE[m[1]]) && !url.pathname.endsWith('/poster.jpg')) {
      return new Response(closedPage(m[1], RELEASE[m[1]]), { status: 404,
        headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
    }
    return env.ASSETS.fetch(request);
  },
};
