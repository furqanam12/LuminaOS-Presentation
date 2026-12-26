// Builds deck.src.html (40-slide master) from deck.flagship.src.html + slides.html.
// Run: node make-master.mjs
import { readFileSync, writeFileSync } from "node:fs";

let html = readFileSync("deck.flagship.src.html", "utf8");
const slides = readFileSync("slides.html", "utf8");

const CSS = `
/* ---------------- master additions ---------------- */
.cards5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;margin-top:28px}
.cards5 .card{padding:24px 24px;transition:transform .3s cubic-bezier(.16,1,.3,1),border-color .3s}
.cards5 .card:hover{transform:translateY(-6px);border-color:rgba(255,55,95,.4)}
.cards5 .ico{margin-bottom:14px}
.cards5 .card h3{font-size:27px}
.cards5 .card p{font-size:22px;line-height:1.4}
.aud{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px}
.aud .card{padding:20px 24px;transition:transform .3s cubic-bezier(.16,1,.3,1),border-color .3s}
.aud .card:hover{transform:translateY(-5px);border-color:rgba(255,55,95,.4)}
.aud .ico{width:48px;height:48px;border-radius:14px;margin-bottom:12px}
.aud .ico svg{width:25px;height:25px}
.aud .card h3{font-size:27px;margin-bottom:6px}
.aud .card p{font-size:21px;line-height:1.38}
.steps.two-col{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 20px}
.steps.two-col li{padding:16px 22px;grid-template-columns:52px minmax(0,1fr);gap:18px}
.steps.two-col .n{width:46px;height:46px;border-radius:14px;font-size:23px}
.steps.two-col b{font-size:26px}
.steps.two-col p{font-size:22px;margin-top:3px}
.bilingual.big{gap:12px;margin-top:22px}
.bilingual.big .bt{padding:12px 20px;gap:14px}
.bilingual.big .bt i{font-size:23px}
.bilingual.big .bt b{font-size:32px}
.test.pend .tv{color:var(--warn)}
.test .tv.small{font-size:30px}
.flow4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:26px}
.flow4 .card{padding:22px 24px;position:relative}
.flow4 .fn{width:46px;height:46px;border-radius:14px;background:rgba(167,139,250,.16);border:1px solid rgba(167,139,250,.4);color:#c4b5fd;font-size:23px;font-weight:700;display:grid;place-items:center;margin-bottom:12px}
.flow4 h3{font-size:27px;margin-bottom:6px}
.flow4 p{font-size:21px;line-height:1.38}
.tests.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.tl.seven{grid-template-columns:repeat(7,minmax(0,1fr));gap:14px}
.tl.seven .tl-item b{font-size:23px}
.tl.seven .tl-item span{font-size:19px;line-height:1.3}
.kv{list-style:none;margin:14px 0 0;padding:0;display:flex;flex-direction:column;gap:9px}
.kv li{display:flex;justify-content:space-between;align-items:baseline;gap:16px;font-size:21px;color:var(--muted);border-bottom:1px solid rgba(255,255,255,.06);padding-bottom:8px}
.kv li:last-child{border-bottom:none}
.kv b{color:#fff;font-weight:600;white-space:nowrap;font-variant-numeric:tabular-nums}
.term.compact .thead{padding:7px 18px}
.term.compact .tbody{padding:10px 20px;font-size:19px;line-height:1.35}
.finale h1{font-size:132px}
.finale .cover-sub{font-size:40px;max-width:1350px}
.finale .cover-sub2{font-size:27px;color:#cfcfdb}
.finale .cover-stats{margin-top:44px}
.finale .cstat{max-width:360px}
.finale .cstat b{font-size:48px}
.finale .cstat span{font-size:22px}
`;
if (!html.includes("/* ---------------- master additions ---------------- */")) {
  html = html.replace("</style>", CSS + "</style>");
}

/* replace the 15 flagship slides with the 40 master slides */
const startMark = "  <!-- 1 · cover -->";
const endMark = "\n  <div class=\"crumbs\"";
const a = html.indexOf(startMark);
const b = html.indexOf(endMark);
if (a < 0 || b < 0 || b <= a) { console.error("slide block markers not found", a, b); process.exit(1); }
html = html.slice(0, a) + slides.trimEnd() + "\n" + html.slice(b);

const patches = [
  ["<title>LuminaOS 1.1 — release briefing</title>", "<title>LuminaOS 1.1 — master briefing</title>"],
  ["LuminaOS 1.1 · release briefing", "LuminaOS 1.1 · master briefing"],
  ['<span id="counter">1 / 15</span>', '<span id="counter">1 / 40</span>'],
  ["LuminaOS 1.1 — release briefing", "LuminaOS 1.1 — master briefing"],
  ["if (n === 4) startBuildSim();", "if (n === 22) startBuildSim();"],
  ["if (n === 11) rewarmHeat();", "if (n === 33) rewarmHeat();"],
  ["if (n === 9 && window.__drawEndurance) {", "if (n === 30 && window.__drawEndurance) {"],
  ["var slide5 = document.querySelector('.slide[data-index=\"5\"]');", "var slide5 = document.querySelector('.slide[data-index=\"6\"]');"],
  ["var slide2 = document.querySelector('.slide[data-index=\"2\"]');", "var slide2 = document.querySelector('.slide[data-index=\"4\"]');"],
  ["/* hotspot auto-cycle on slide 5 */", "/* hotspot auto-cycle on slide 6 */"],
  ["/* build simulation on slide 4 */", "/* build simulation on slide 22 */"],
  ["/* trigger endurance draw when slide 9 chart frag reveals */", "/* trigger endurance draw when slide 30 chart frag reveals */"],
];
for (const [from, to] of patches) {
  if (!html.includes(from)) { console.error("patch target not found: " + from); process.exit(1); }
  html = html.split(from).join(to);
}

/* sanity: 40 slides, expected ids */
const idx = [...html.matchAll(/<section class="slide[^"]*"[^>]*data-index="(\d+)"/g)].map((m) => Number(m[1]));
if (idx.length !== 40 || idx.some((n, i) => n !== i + 1)) {
  console.error("slide indices wrong:", idx.join(","));
  process.exit(1);
}
for (const id of ["esvg", "heat", "term1", "runbuild", "ba"]) {
  if (!html.includes('id="' + id + '"')) { console.error("missing id " + id); process.exit(1); }
}
writeFileSync("deck.src.html", html);
console.log("deck.src.html written:", html.length, "bytes; slides:", idx.length);
