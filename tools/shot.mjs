import { launch } from "./browser.mjs";
import { mkdirSync } from "node:fs";
const out = process.argv[2] || "./shots";
mkdirSync(out, { recursive: true });
const FR = { 2: 3, 6: 2, 9: 3, 10: 3, 11: 3, 12: 2, 13: 2, 14: 2, 15: 2 };
const browser = await launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
const errs = [];
page.on("pageerror", (e) => errs.push(e.message));
page.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
await page.goto(new URL("../src/deck/deck.html#1", import.meta.url).href, { waitUntil: "load" });
await page.evaluate(() => { const b = document.getElementById("boot"); if (b) b.classList.add("done"); });
await page.waitForTimeout(1700);
for (let i = 1; i <= 15; i++) {
  if (i > 1) {
    for (let p = 0; p < 8; p++) {
      const h = await page.evaluate(() => location.hash);
      if (h === "#" + i) break;
      await page.keyboard.press("ArrowRight");
      await page.waitForTimeout(400);
    }
    for (let f = 0; f < (FR[i] || 0); f++) {
      await page.keyboard.press("ArrowRight");
      await page.waitForTimeout(430);
    }
    await page.waitForTimeout(1500);
  }
  await page.screenshot({ path: `${out}/s${String(i).padStart(2, "0")}.png` });
}
console.log("errors:", errs.length ? errs.join(" | ") : "none");
await browser.close();
