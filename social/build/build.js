// Build Sweetys Spa posts (1080x1350) from a JSON spec.
// Usage: node social/build/build.js spec.json outdir
// spec: [{out, layout:"card"|"arch"|"split", bg, photo, headline, kicker?, name, price, was?, note?}]
// Real logo file and real store photos are placed as-is (never regenerated).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , specPath, outDir] = process.argv;
const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const base = path.dirname(path.resolve(specPath));
const ROOT = path.resolve(__dirname, '..');
const url = p => 'data:' + (p.endsWith('.png') ? 'image/png' : 'image/jpeg') + ';base64,' + fs.readFileSync(path.isAbsolute(p) ? p : path.join(base, p)).toString('base64');
const LOGO = url(path.join(ROOT, 'assets/logo.jpg'));
const bgPath = b => path.join(ROOT, 'images', `bg-${b}.png`);
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const FONTS = `<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400;1,500&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">`;
const priceHtml = s => `<div class="pill">${esc(s.price)}${s.was ? ` <s>${esc(s.was)}</s>` : ''}</div>`;
const nameSize = n => n.length > 70 ? 30 : n.length > 45 ? 36 : 44;
const css = `*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:'Playfair Display',serif;color:#4a2a35}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.logo{border-radius:26px;overflow:hidden;box-shadow:0 10px 30px rgba(120,60,80,.18);background:#fbf6f2}
.logo img{width:100%;height:100%;object-fit:cover;display:block}
.pill{display:inline-block;background:#e0789a;color:#fff;font-family:Montserrat,sans-serif;font-weight:700;font-size:34px;padding:12px 34px;border-radius:999px}
.pill s{font-weight:600;opacity:.8;font-size:26px;margin-left:8px}
.url{font-family:Montserrat,sans-serif;font-weight:800;font-size:58px;color:#6b2c45;letter-spacing:.5px}
.kicker{font-family:Montserrat,sans-serif;font-weight:700;font-size:24px;letter-spacing:5px;text-transform:uppercase;color:#c25a7f}`;
function card(s) {
  return `<div class="bg" style="background-image:url(${url(bgPath(s.bg))})"></div>
<div class="logo" style="position:absolute;left:390px;top:36px;width:300px;height:250px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
<div style="position:absolute;top:300px;width:100%;text-align:center;font-style:italic;font-size:52px;color:#7a3550;text-shadow:0 0 18px #fff8f4,0 0 8px #fff8f4">${esc(s.headline)}</div>
<div style="position:absolute;left:230px;top:390px;width:620px;height:560px;border-radius:30px;border:8px solid #fff;overflow:hidden;background:#fff;box-shadow:0 14px 40px rgba(90,40,60,.22)"><img src="${url(s.photo)}" style="width:100%;height:100%;object-fit:cover;object-position:${s.pos||'center'}"></div>
<div style="position:absolute;left:70px;right:70px;top:985px;bottom:40px;background:rgba(255,250,248,.9);border-radius:30px;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding:16px 40px;text-align:center">
${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}<div style="font-size:${nameSize(s.name)}px;line-height:1.2">${esc(s.name)}</div>${priceHtml(s)}<div class="url">sweetysspa.com</div></div>`;
}
function arch(s) {
  return `<div class="bg" style="background:#f7e6e4"></div>
<div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 10%,#fbefe9 0,#f4d9d8 55%,#eec7cb 100%)"></div>
<div class="logo" style="position:absolute;left:60px;top:50px;width:300px;height:250px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
${s.kicker ? `<div class="kicker" style="position:absolute;right:70px;top:95px;text-align:right">${esc(s.kicker)}</div>` : ''}
<div style="position:absolute;right:70px;top:140px;width:640px;text-align:right;font-size:62px;line-height:1.08;color:#6b2c45">${s.headline}</div>
<div style="position:absolute;left:170px;top:400px;width:740px;height:620px;border-radius:370px 370px 34px 34px;overflow:hidden;border:10px solid #fffaf7;box-shadow:0 20px 50px rgba(110,50,70,.25);background:#fff"><img src="${url(s.photo)}" style="width:100%;height:100%;object-fit:cover;object-position:${s.pos||'center'}"></div>
<div style="position:absolute;left:60px;right:60px;top:1045px;text-align:center"><div style="font-size:${Math.min(nameSize(s.name),40)}px;line-height:1.2;margin-bottom:16px">${esc(s.name)}</div>${priceHtml(s)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:#6b2c45;display:flex;align-items:center;justify-content:center"><div class="url" style="color:#fff">sweetysspa.com</div></div>`;
}
function split(s) {
  return `<div class="bg" style="background:#fbf3ee"></div>
<div style="position:absolute;left:0;top:0;width:560px;height:1350px;overflow:hidden"><div class="bg" style="background-image:url(${url(bgPath(s.bg))});filter:saturate(.9)"></div>
<div style="position:absolute;left:50px;top:300px;width:460px;height:640px;border-radius:24px;overflow:hidden;border:8px solid #fff;box-shadow:0 16px 40px rgba(90,40,60,.25);background:#fff"><img src="${url(s.photo)}" style="width:100%;height:100%;object-fit:cover;object-position:${s.pos||'center'}"></div></div>
<div class="logo" style="position:absolute;left:640px;top:60px;width:340px;height:283px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
<div style="position:absolute;left:610px;right:50px;top:400px">${s.kicker ? `<div class="kicker" style="margin-bottom:22px">${esc(s.kicker)}</div>` : ''}
<div style="font-size:64px;line-height:1.08;color:#6b2c45">${s.headline}</div>
<div style="width:90px;height:4px;background:#e0789a;margin:34px 0"></div>
<div style="font-size:${Math.min(nameSize(s.name),36)}px;line-height:1.25;margin-bottom:24px">${esc(s.name)}</div>${priceHtml(s)}
${s.note ? `<div style="font-family:Montserrat,sans-serif;font-weight:600;font-size:22px;color:#8a5a6a;margin-top:22px">${esc(s.note)}</div>` : ''}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:130px;background:#e9b9c6;display:flex;align-items:center;justify-content:center"><div class="url">sweetysspa.com</div></div>`;
}
const L = { card, arch, split };
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const s of spec) {
    await p.setContent(`<!doctype html><html><head>${FONTS}<style>${css}</style></head><body>${L[s.layout](s)}</body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(outDir, s.out) });
    console.log('built', s.out);
  }
  await b.close();
})();
