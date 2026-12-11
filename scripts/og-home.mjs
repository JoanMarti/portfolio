// Share image for the home page and every page without its own (1200x630).
// Usage: NODE_PATH=$(npm root -g) node scripts/og-home.mjs  → writes public/og-principal.png; rebuild afterwards.
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');

const photo = readFileSync('public/joan-marti-diez-square.webp').toString('base64');
const html = `<!doctype html><html><head>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;640;700&display=swap" rel="stylesheet">
<style>
  *{box-sizing:border-box;margin:0}
  body{width:1200px;height:630px;background:#0c1117;color:#f2f3ef;font-family:'Schibsted Grotesk',system-ui,sans-serif;position:relative;overflow:hidden;isolation:isolate}
  .light{position:absolute;inset:0;z-index:-1}
  .light i{position:absolute;left:-20%;width:140%;border-radius:50%;filter:blur(46px);mix-blend-mode:screen}
  .l1{top:6%;height:120px;background:radial-gradient(closest-side,rgb(47 87 255/.95),rgb(47 87 255/0));transform:translateX(12%)}
  .l2{top:27%;height:70px;background:radial-gradient(closest-side,rgb(225 235 255/.5),rgb(225 235 255/0));transform:translateX(18%)}
  .l3{top:42%;height:140px;background:radial-gradient(closest-side,rgb(0 190 170/.45),rgb(0 190 170/0));transform:translateX(22%)}
  .light::after{content:'';position:absolute;inset:0;background:linear-gradient(transparent 50%,#0c1117 95%)}
  .grain{position:absolute;inset:0;z-index:-1;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
  main{position:absolute;inset:0;padding:56px 64px 60px;display:flex;flex-direction:column}
  .by{display:flex;align-items:center;gap:16px;font-size:22px}
  .by img{width:60px;height:60px;border-radius:50%;object-fit:cover}
  .by strong{display:block;font-weight:600}
  .by span{color:#8f9aa5;font-size:19px}
  .url{position:absolute;right:64px;top:74px;font-size:20px;font-weight:600;color:#c5ccd3}
  h1{margin-top:auto;font-size:76px;font-weight:640;line-height:1;letter-spacing:-.035em;max-width:17ch}
  h1 span{display:block;color:#8f9aa5}
  p{margin-top:26px;font-size:25px;line-height:1.4;color:#c5ccd3;max-width:60ch}
</style></head><body>
<div class="light"><i class="l1"></i><i class="l2"></i><i class="l3"></i></div><div class="grain"></div>
<main>
  <div class="by"><img src="data:image/webp;base64,${photo}" alt=""><div><strong>Joan Martí Díez</strong><span>Zug, Switzerland</span></div></div>
  <div class="url">campecha.com</div>
  <h1>Design where mistakes are expensive. <span>Principal Product Designer.</span></h1>
  <p>16 years designing complex, data-heavy products in fintech, trading and marketplaces.</p>
</main></body></html>`;

const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.setContent(html, { waitUntil: 'networkidle' });
await p.screenshot({ path: process.argv[2] || 'public/og-principal.png' });
await b.close();
