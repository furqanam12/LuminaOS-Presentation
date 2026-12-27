import { launch } from "../browser.mjs";
const dir = new URL("../../presentation/", import.meta.url).href;
const browser = await launch();
const out = { errs: [] };
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
page.on("pageerror", (e) => out.errs.push("PAGEERROR " + e.message));
page.on("console", (m) => { if (m.type() === "error") out.errs.push("CONSOLE " + m.text()); });
await page.goto(dir + "luminaos-1.1-briefing.html#1", { waitUntil: "load" });
await page.evaluate(() => { const b = document.getElementById("boot"); if (b) b.classList.add("done"); });
await page.keyboard.press("Shift");
await page.waitForTimeout(1500);
/* walk all slides with ArrowRight, counting steps */
let steps = 0, seen = [];
for (let i = 0; i < 80; i++) {
  const h = await page.evaluate(() => location.hash);
  if (!seen.includes(h)) seen.push(h);
  if (h === "#15") break;
  await page.keyboard.press("ArrowRight"); await page.waitForTimeout(260); steps++;
}
out.walk = { steps, seen: seen.join(",") };
/* keys on slide 11 */
await page.evaluate(() => { location.hash = "#11"; }); await page.waitForTimeout(900);
await page.keyboard.press("d"); await page.waitForTimeout(500);
out.d = await page.evaluate(() => ({ open: document.body.classList.contains("appx-open"), rows: document.querySelectorAll("#appxrows .arow").length }));
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
await page.keyboard.press("q"); await page.waitForTimeout(400);
out.q = await page.evaluate(() => ({ open: document.body.classList.contains("quiz-open"), cards: document.querySelectorAll("#quizgrid .qcard").length }));
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
await page.keyboard.press("k"); await page.waitForTimeout(400);
out.k = await page.evaluate(() => ({ open: document.body.classList.contains("cheat-open"), rows: document.querySelectorAll("#cheatgrid div").length }));
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
await page.keyboard.press("u"); await page.waitForTimeout(300);
out.u = await page.evaluate(() => ({ on: document.body.classList.contains("urdu-on"), txt: document.getElementById("urdu").textContent.slice(0, 30) }));
await page.keyboard.press("u"); await page.waitForTimeout(200);
await page.keyboard.press("?"); await page.waitForTimeout(400);
out.help = await page.evaluate(() => ({ open: document.body.classList.contains("help-open"), rows: document.querySelectorAll("#help dt").length }));
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
/* overlay blocks navigation: open quiz, press ArrowRight, slide must not change */
await page.keyboard.press("q"); await page.waitForTimeout(300);
await page.keyboard.press("ArrowRight"); await page.waitForTimeout(400);
out.blocked = await page.evaluate(() => location.hash);
await page.keyboard.press("Escape"); await page.waitForTimeout(300);
/* slider drag must not navigate */
await page.evaluate(() => { location.hash = "#12"; }); await page.waitForTimeout(900);
const ba = await page.$("#ba"); const box = await ba.boundingBox();
await page.mouse.move(box.x + box.width * 0.5, box.y + box.height * 0.5);
await page.mouse.down(); await page.mouse.move(box.x + box.width * 0.2, box.y + box.height * 0.5, { steps: 6 }); await page.mouse.up();
await page.waitForTimeout(400);
out.slider = await page.evaluate(() => ({ hash: location.hash, now: document.getElementById("ba").getAttribute("aria-valuenow") }));
/* autoplay advances from slide 15? use slide 14 (short) */
await page.evaluate(() => { location.hash = "#14"; }); await page.waitForTimeout(700);
await page.keyboard.press("p"); await page.waitForTimeout(300);
out.auto = await page.evaluate(() => document.body.classList.contains("auto"));
await page.keyboard.press("p"); await page.waitForTimeout(200);
/* embed mode */
const emb = await browser.newPage({ viewport: { width: 1280, height: 720 } });
emb.on("pageerror", (e) => out.errs.push("EMB " + e.message));
await emb.goto(dir + "luminaos-1.1-briefing.html?embed=1#9", { waitUntil: "load" });
await emb.waitForTimeout(1200);
out.embed = await emb.evaluate(() => ({ cls: document.body.className, active: document.querySelector(".slide.active").getAttribute("data-index"), hud: getComputedStyle(document.querySelector(".hud")).display, line: document.querySelector("#esvg .eline").style.strokeDashoffset }));
await emb.close();
/* print mode */
const pr = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
pr.on("pageerror", (e) => out.errs.push("PRINT " + e.message));
await pr.goto(dir + "luminaos-1.1-briefing.html?print=1#15", { waitUntil: "load" });
await pr.waitForTimeout(1800);
out.print = await pr.evaluate(() => ({ cls: document.body.className, visible: [...document.querySelectorAll(".slide")].filter(s => getComputedStyle(s).display !== "none").length, fragsOn: document.querySelectorAll(".frag.on").length }));
await pr.close();
/* reduced motion */
const ctx2 = await browser.newContext({ viewport: { width: 1920, height: 1080 }, reducedMotion: "reduce" });
const rm = await ctx2.newPage();
rm.on("pageerror", (e) => out.errs.push("RM " + e.message));
await rm.goto(dir + "luminaos-1.1-briefing.html#2", { waitUntil: "load" });
await rm.waitForTimeout(900);
out.rm = await rm.evaluate(() => ({ fragsOn: document.querySelectorAll(".slide.active .frag.on").length, total: document.querySelectorAll(".slide.active .frag").length, bootDone: document.getElementById("boot").classList.contains("done") }));
await rm.keyboard.press("ArrowRight"); await rm.waitForTimeout(500);
out.rmNext = await rm.evaluate(() => location.hash);
await ctx2.close();
console.log(JSON.stringify(out, null, 1));
await browser.close();
