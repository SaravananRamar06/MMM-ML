// Build printable PDFs of the end-semester examination pack.
//
//   node scripts/build_endsem_pack.cjs
//
// Reads  docs/exam-preparation/endsem-2026/0[1-5]-*.md
// Writes output/pdf/endsem-2026/<same name>.pdf, and endsem-2026-pack.pdf with all five in reading order
//
// Same approach as scripts/build_study_guide.cjs: pandoc (2.19 or later) turns each Markdown file
// into standalone HTML, and Playwright's Chromium prints it to A4. The files are read as GitHub
// Markdown (gfm), so they print as they render on GitHub: lists and headings directly after a line
// of text, and plain carets in formulas such as e^(-Q/RT). Nothing is fetched from the network.

const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const SRC_DIR = path.join(ROOT, 'docs/exam-preparation/endsem-2026');
const OUT_DIR = path.join(ROOT, 'output/pdf/endsem-2026');
const FILES = [
  ['01-trend-analysis.md', 'Step 1: trend in last year\'s paper'],
  ['02-part-b-question-bank.md', 'Steps 2-3: Part B question bank'],
  ['03-part-a-framework.md', 'Step 4: Part A framework'],
  ['04-revision-sheet.md', 'Revision sheet', true],
  ['05-concepts-explained.md', 'The four core ideas explained'],
];

// Denser print for the revision sheet, so that it fits about two A4 pages.
const COMPACT = `
@page { margin: 10mm 12mm 13mm 12mm; }
html { font-size: 8.6pt; }
body { line-height: 1.25; }
h1 { font-size: 13pt; margin: 0 0 4pt; }
h2 { font-size: 10.5pt; margin: 7pt 0 3pt; }
p, li { margin: 1pt 0; }
table { font-size: 7.4pt; margin: 3pt 0 5pt; }
th, td { padding: 1.2pt 3pt; }
`;

const CSS = `
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
html { font-size: 10pt; }
body { font-family: "Liberation Serif", "DejaVu Serif", serif; line-height: 1.36; color: #1b1b1b;
       max-width: none; margin: 0; padding: 0; background: #fff; }
h1, h2, h3, h4 { font-family: "Liberation Sans", "DejaVu Sans", sans-serif; color: #12325a; line-height: 1.22;
                 break-after: avoid; page-break-after: avoid; }
h1 { font-size: 17pt; margin: 10pt 0 6pt; border-bottom: 2px solid #12325a; padding-bottom: 3pt; }
h2 { font-size: 13pt; margin: 12pt 0 5pt; border-bottom: 1px solid #c9d3e0; padding-bottom: 2pt; }
h3 { font-size: 11pt; margin: 12pt 0 4pt; background: #eef4fb; padding: 3pt 5pt; border-left: 4px solid #2f6db5; }
p { margin: 3pt 0 5pt; }
ul, ol { margin: 2pt 0 5pt; padding-left: 17pt; }
li { margin: 1pt 0; }
table { border-collapse: collapse; margin: 5pt 0 8pt; font-family: "Liberation Sans", "DejaVu Sans", sans-serif;
        font-size: 8.3pt; width: 100%; }
tr { break-inside: avoid; page-break-inside: avoid; }
th, td { border: 1px solid #c3ccd8; padding: 2.2pt 4pt; vertical-align: top; }
th { background: #e8eef6; font-weight: 600; }
tbody tr:nth-child(even) td { background: #f7f9fc; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.2pt; background: #f2f4f7; padding: 0 2pt; border-radius: 2px; }
pre { background: #f2f4f7; padding: 5pt 7pt; border-radius: 3px; white-space: pre; overflow: hidden;
      font-size: 6.6pt; line-height: 1.25; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: inherit; }
hr { border: none; border-top: 1px solid #c9d3e0; margin: 8pt 0; }
a { color: #1d4f91; text-decoration: none; }
header#title-block-header { display: none; }
`;

// The whole pack in one PDF, in the reading order of the pack README.
const COMBINED = ['04-revision-sheet.md', '05-concepts-explained.md', '01-trend-analysis.md',
  '02-part-b-question-bank.md', '03-part-a-framework.md'];
const PAGE_BREAK = '\n\n<div style="break-before: page; page-break-before: always;"></div>\n\n';

async function print(browser, src, out, label, cssFiles, tmp) {
  const html = path.join(tmp, path.basename(out).replace(/\.pdf$/, '.html'));
  execFileSync('pandoc', [
    src, '--from', 'gfm', '--to', 'html5', '--standalone', '--embed-resources',
    ...cssFiles.flatMap((c) => ['--css', c]), '--resource-path', SRC_DIR,
    '--metadata', `title=Team 8 end-semester pack: ${label}`, '--metadata', 'lang=en-GB', '--output', html,
  ], { stdio: 'inherit' });
  const page = await browser.newPage();
  await page.goto('file://' + html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: out, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="width:100%;font-family:Liberation Sans,sans-serif;font-size:7.5pt;color:#666;'
      + 'padding:0 14mm;display:flex;justify-content:space-between;">'
      + `<span>Team 8 · ME5127 end-semester pack · ${label}</span>`
      + '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
  });
  await page.close();
  console.log('wrote', path.relative(ROOT, out));
}

async function main() {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'endsem-pack-'));
  const css = path.join(tmp, 'pack.css');
  fs.writeFileSync(css, CSS);
  const compactCss = path.join(tmp, 'compact.css');
  fs.writeFileSync(compactCss, COMPACT);
  fs.mkdirSync(OUT_DIR, { recursive: true });
  const browser = await chromium.launch();
  try {
    for (const [name, label, compact] of FILES) {
      await print(browser, path.join(SRC_DIR, name), path.join(OUT_DIR, name.replace(/\.md$/, '.pdf')),
        label, compact ? [css, compactCss] : [css], tmp);
    }
    const joined = path.join(tmp, 'endsem-2026-pack.md');
    fs.writeFileSync(joined, COMBINED.map((n) => fs.readFileSync(path.join(SRC_DIR, n), 'utf8')).join(PAGE_BREAK));
    await print(browser, joined, path.join(OUT_DIR, 'endsem-2026-pack.pdf'), 'complete pack', [css], tmp);
  } finally {
    await browser.close();
    fs.rmSync(tmp, { recursive: true, force: true });
  }
}

main().catch((err) => { console.error(err); process.exit(1); });
