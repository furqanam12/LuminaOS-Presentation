import { launch } from "../browser.mjs";
import { mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
const shotsDir = fileURLToPath(new URL("../../build/shots/", import.meta.url));
mkdirSync(shotsDir, { recursive: true });
const browser = await launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
const errs = [];
page.on("pageerror", (e) => errs.push("PAGEERROR: " + e.message));
page.on("console", (m) => { if (m.type() === "error") errs.push("CONSOLE: " + m.text()); });
const url = new URL("../../src/deck/deck.html", import.meta.url).href;
const out = {};
await page.goto(url + "#1", { waitUntil: "load" });
await page.evaluate(() => { const b = document.getElementById("boot"); if (b) b.classList.add("done"); });
await page.keyboard.press("Shift");
await page.waitForTimeout(1600);
out.title = await page.title();
out.slide1 = await page.evaluate(() => document.querySelector(".slide.active h1").textContent.trim());
/* next button should step fragments, not skip */
await page.keyboard.press("ArrowRight"); await page.waitForTimeout(700);
out.afterRight = await page.evaluate(() => location.hash);
/* nav button next on slide 2: should reveal frag 1 first (not jump to slide 3) */
await page.click("#next"); await page.waitForTimeout(500);
out.afterBtnNext = await page.evaluate(() => ({ hash: location.hash, fragsOn: document.querySelectorAll(".slide.active .frag.on").length }));
await page.click("#next"); await page.waitForTimeout(500);
out.afterBtnNext2 = await page.evaluate(() => ({ hash: location.hash, fragsOn: document.querySelectorAll(".slide.active .frag.on").length }));
/* direct nav to slide 9: chart drawn? */
await page.evaluate(() => { location.hash = "#9"; });
await page.waitForTimeout(1400);
out.s9 = await page.evaluate(() => ({ active: document.querySelector(".slide.active").getAttribute("data-index"), line: document.querySelector("#esvg .eline") ? document.querySelector("#esvg .eline").style.strokeDashoffset : "none", area: document.querySelector("#esvg .earea") ? document.querySelector("#esvg .earea").className.baseVal : "none" }));
/* heatmap click -> evidence card */
await page.evaluate(() => { location.hash = "#11"; });
await page.waitForTimeout(1000);
await page.evaluate(() => { document.querySelectorAll(".heat i")[7].click(); });
await page.waitForTimeout(500);
out.ev = await page.evaluate(() => ({ open: document.body.classList.contains("ev-open"), id: document.getElementById("evid").textContent, req: document.getElementById("evreq").textContent, stat: document.getElementById("evstat").textContent, ev: document.getElementById("evev").textContent.slice(0, 80) }));
await page.screenshot({ path: shotsDir + "t6-ev.png" });
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
/* apps list */
await page.keyboard.press("a"); await page.waitForTimeout(600);
out.apps = await page.evaluate(() => ({ open: document.body.classList.contains("list-open"), rows: document.querySelectorAll("#listrows .lrow").length, title: document.getElementById("listtitle").textContent }));
await page.screenshot({ path: shotsDir + "t6-apps.png" });
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
/* evidence register */
await page.keyboard.press("e"); await page.waitForTimeout(600);
out.gate = await page.evaluate(() => ({ open: document.body.classList.contains("list-open"), rows: document.querySelectorAll("#listrows .lrow").length, title: document.getElementById("listtitle").textContent }));
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
/* palette */
await page.keyboard.press("Control+k"); await page.waitForTimeout(500);
out.pal = await page.evaluate(() => ({ open: document.body.classList.contains("pal-open"), items: document.querySelectorAll("#pallist .pal-item").length }));
await page.keyboard.type("urdu"); await page.waitForTimeout(300);
out.palFiltered = await page.evaluate(() => document.querySelectorAll("#pallist .pal-item").length);
await page.screenshot({ path: shotsDir + "t6-pal.png" });
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
/* notes 5-section */
await page.keyboard.press("n"); await page.waitForTimeout(400);
out.notes = await page.evaluate(() => ({ open: document.body.classList.contains("notes-open"), secs: document.querySelectorAll("#notes-list .nsec").length, first: document.querySelector("#notes-list .nsec") ? document.querySelector("#notes-list .nsec").textContent.slice(0, 60) : "" }));
await page.keyboard.press("n"); await page.waitForTimeout(300);
/* high contrast */
await page.keyboard.press("h"); await page.waitForTimeout(400);
out.hc = await page.evaluate(() => document.body.classList.contains("hc"));
await page.screenshot({ path: shotsDir + "t6-hc.png" });
await page.keyboard.press("h"); await page.waitForTimeout(300);
/* reading mode */
await page.keyboard.press("r"); await page.waitForTimeout(600);
out.read = await page.evaluate(() => ({ on: document.body.classList.contains("read"), zoom: document.getElementById("stage").style.zoom, scrollH: document.documentElement.scrollHeight }));
await page.screenshot({ path: shotsDir + "t6-read.png" });
await page.keyboard.press("r"); await page.waitForTimeout(500);
out.readOff = await page.evaluate(() => ({ on: document.body.classList.contains("read"), zoom: document.getElementById("stage").style.zoom }));
/* sync state written */
out.sync = await page.evaluate(() => { try { return JSON.parse(localStorage.getItem("lumina-deck-state")).slide; } catch (e) { return "ERR " + e.message; } });
/* autoplay timeline: P then check body.auto and that it advances after slide duration */
await page.evaluate(() => { location.hash = "#15"; });
await page.waitForTimeout(800);
await page.keyboard.press("p"); await page.waitForTimeout(500);
out.autoOn = await page.evaluate(() => document.body.classList.contains("auto"));
await page.keyboard.press("p"); await page.waitForTimeout(300);
out.autoOff = await page.evaluate(() => document.body.classList.contains("auto"));
/* slider keyboard */
await page.evaluate(() => { location.hash = "#12"; });
await page.waitForTimeout(900);
await page.focus("#ba");
await page.keyboard.press("ArrowLeft"); await page.keyboard.press("ArrowLeft"); await page.waitForTimeout(300);
out.slider = await page.evaluate(() => ({ now: document.getElementById("ba").getAttribute("aria-valuenow"), txt: document.getElementById("ba").getAttribute("aria-valuetext"), hash: location.hash }));
out.errs = errs;
console.log(JSON.stringify(out, null, 1));
await browser.close();
