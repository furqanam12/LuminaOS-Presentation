import { launch } from "./browser.mjs";
import { fileURLToPath } from "node:url";
const browser = await launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
await page.goto(new URL("../src/deck/deck.html?print=1#15", import.meta.url).href, { waitUntil: "load" });
await page.waitForTimeout(2500);
await page.pdf({
  path: fileURLToPath(new URL("../presentation/luminaos-1.1-briefing.pdf", import.meta.url)),
  width: "1920px", height: "1080px", printBackground: true, pageRanges: "", margin: { top: 0, bottom: 0, left: 0, right: 0 }
});
console.log("pdf written");
await browser.close();
