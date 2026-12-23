// Checks every link, image and script inside the built site, with #anchors. Needs `pnpm build`.
import { existsSync, globSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const ORIGIN = "https://host39.github.io";
const BASE = "/wikilab/";
const pages = new Map();

const read = (file) => {
  if (!pages.has(file)) {
    const html = readFileSync(file, "utf8");
    pages.set(file, {
      ids: new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((match) => match[1])),
      links: [...html.matchAll(/<(?:a|link|img|script|source)\s[^>]*?(?:href|src)="([^"]+)"/g)].map(
        (match) => match[1].replaceAll("&amp;", "&")
      ),
    });
  }
  return pages.get(file);
};

const problems = [];
let checked = 0;

for (const page of globSync("dist/**/*.html")) {
  const path = page.replace(/^dist\//, BASE).replace(/index\.html$/, "");
  // The 404 page names an address of its own that no server has to answer.
  if (page === "dist/404.html") continue;
  for (const link of read(page).links) {
    const url = new URL(link, ORIGIN + path);
    if (url.origin !== ORIGIN) continue;
    checked += 1;
    if (!url.pathname.startsWith(BASE)) {
      problems.push(`${page}: ${link} leaves the site`);
      continue;
    }
    let target = join("dist", decodeURIComponent(url.pathname.slice(BASE.length)));
    if (existsSync(target) && statSync(target).isDirectory()) target = join(target, "index.html");
    if (!existsSync(target)) problems.push(`${page}: ${link} does not exist`);
    else if (url.hash && target.endsWith(".html")) {
      if (!read(target).ids.has(decodeURIComponent(url.hash.slice(1)))) {
        problems.push(`${page}: ${link} has no such section`);
      }
    }
  }
}

if (checked === 0) problems.push("Found no links. Did the build run?");
if (problems.length > 0) {
  console.error([...new Set(problems)].join("\n"));
  process.exit(1);
}
console.log(`${checked} links inside the site work.`);
