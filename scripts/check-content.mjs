// Rules for the pages that no other tool checks. Run by `pnpm check`.
import { globSync, readFileSync } from "node:fs";

const REQUIRED = ["What It Does", "Strengths", "Limits", "Performance", "Owner's Verdict"];
const problems = [];

for (const file of globSync("src/content/docs/**/*.{md,mdx}")) {
  const text = readFileSync(file, "utf8");
  const report = (message) => problems.push(`${file}: ${message}`);

  if (text.includes("\u2014")) report("uses an em-dash");
  if (/\bhome[ -]lab/i.test(text)) report('write "homelab" as one word');

  if (/\/tools\/.+\//.test(file)) {
    const headings = [...text.matchAll(/^## (.+)$/gm)].map((match) => match[1]);
    if (headings.join() !== REQUIRED.join()) {
      report(`needs exactly these sections, in this order: ${REQUIRED.join(", ")}`);
    }
    for (const part of ["ToolFacts", "ToolMeasurements", "ToolVerdict"]) {
      if (!text.includes(`<${part} />`)) report(`does not show <${part} />`);
    }
  }
}

if (problems.length > 0) {
  console.error(problems.join("\n"));
  process.exit(1);
}
console.log("Pages follow the content rules.");
