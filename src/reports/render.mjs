import { launch } from "../../tools/browser.mjs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const out = path.resolve(here, "..", "..", "presentation", "reports");
const docs = [
  ["technical-report.html", "luminaos-1.1-technical-report.pdf"],
  ["executive-summary.html", "luminaos-1.1-executive-summary.pdf"],
  ["speaker-notes.html", "luminaos-1.1-speaker-notes.pdf"],
  ["known-issues.html", "luminaos-1.1-known-issues.pdf"],
];

const browser = await launch();
for (const [src, pdf] of docs) {
  const page = await browser.newPage();
  await page.goto(pathToFileURL(path.join(here, src)).href, { waitUntil: "load" });
  await page.emulateMedia({ media: "print" });
  await page.pdf({
    path: path.join(out, pdf),
    format: "A4",
    printBackground: true,
    preferCSSPageSize: true,
    margin: { top: "0", right: "0", bottom: "0", left: "0" },
  });
  await page.close();
  console.log("rendered", pdf);
}
await browser.close();
