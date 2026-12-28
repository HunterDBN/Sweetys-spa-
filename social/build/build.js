// Build Sweetys Spa posts (1080x1350) from a JSON spec.
// Usage: node social/build/build.js spec.json outdir
// spec: [{out, layout:"card"|"arch"|"split"|"slide"|"explain"|"end"|"info", bg, photo, headline, kicker?, name, price, was?, note?, steps?, points?, body?, idx?, of?}]
// Carousel (5 slides): slide (product) -> explain (what it does) -> explain (how to use, steps) -> explain (why buy, points) -> end.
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
.pill{display:inline-block;white-space:nowrap;background:#e0789a;color:#fff;font-family:Montserrat,sans-serif;font-weight:700;font-size:34px;padding:12px 34px;border-radius:999px}
.pill s{font-weight:600;opacity:.8;font-size:26px;margin-left:8px}
.url{font-family:Montserrat,sans-serif;font-weight:800;font-size:58px;color:#6b2c45;letter-spacing:.5px}
.kicker{font-family:Montserrat,sans-serif;font-weight:700;font-size:24px;letter-spacing:5px;text-transform:uppercase;color:#c25a7f}`;
function card(s) {
  return `<div class="bg" style="background-image:url(${url(bgPath(s.bg))})"></div>
<div class="logo" style="position:absolute;left:390px;top:36px;width:300px;height:250px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
<div style="position:absolute;top:300px;width:100%;text-align:center;font-style:italic;font-size:52px;color:#7a3550;text-shadow:0 0 18px #fff8f4,0 0 8px #fff8f4"><span class="chl">${esc(s.headline)}</span></div>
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

// Carousel product slide: shared background (bg), logo top-left corner, photo large, name + price, URL. s.idx/s.of for dots.
function dots(s){ if(!s.of) return ''; let h=''; for(let i=1;i<=s.of;i++) h+=`<span style="display:inline-block;width:14px;height:14px;border-radius:50%;margin:0 6px;background:${i===s.idx?'#c25a7f':'rgba(194,90,127,.3)'}"></span>`; return `<div style="position:absolute;left:0;right:0;bottom:150px;text-align:center">${h}</div>`; }
function slideBg(s){ return s.bg ? `<div class="bg" style="background-image:url(${url(bgPath(s.bg))})"></div><div class="bg" style="background:rgba(255,248,244,.35)"></div>` : `<div class="bg" style="background:radial-gradient(circle at 30% 0%,#fdf3ee 0,#f6dedd 60%,#efcdd0 100%)"></div>`; }
function slide(s) {
  return `${slideBg(s)}
<div class="logo" style="position:absolute;left:50px;top:44px;width:250px;height:208px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
${s.kicker ? `<div class="kicker xk" style="position:absolute;right:60px;top:70px;text-align:right;text-shadow:0 0 12px #fff8f4">${esc(s.kicker)}</div>` : ''}
${s.headline ? `<div class="hl" style="position:absolute;right:60px;top:115px;width:640px;text-align:right;font-style:italic;font-size:50px;line-height:1.1;color:#6b2c45;text-shadow:0 0 18px #fff8f4,0 0 8px #fff8f4">${s.headline}</div>` : ''}
<div style="position:absolute;left:160px;top:290px;width:760px;height:640px;border-radius:30px;border:9px solid #fff;overflow:hidden;background:#fff;box-shadow:0 16px 44px rgba(90,40,60,.25)"><img src="${url(s.photo)}" style="width:100%;height:100%;object-fit:cover;object-position:${s.pos||'center'}"></div>
<div style="position:absolute;left:70px;right:70px;top:960px;height:210px;background:rgba(255,250,248,.92);border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding:10px 40px;text-align:center">
<div style="font-size:${s.name.length>90?27:s.name.length>45?32:38}px;line-height:1.2">${esc(s.name)}</div>${priceHtml(s)}</div>
${dots(s)}
<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:rgba(107,44,69,.94);display:flex;align-items:center;justify-content:center"><div class="url" style="color:#fff">sweetysspa.com</div></div>`;
}
// Carousel end slide: big centered logo, business name, URL.
function end(s) {
  return `${slideBg(s)}
<div class="logo" style="position:absolute;left:240px;top:250px;width:600px;height:500px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
<div style="position:absolute;left:0;right:0;top:800px;text-align:center;font-size:72px;color:#6b2c45;text-shadow:0 0 18px #fff8f4">Sweety's Spa</div>
<div style="position:absolute;left:0;right:0;top:900px;text-align:center;font-style:italic;font-size:38px;color:#7a3550;text-shadow:0 0 14px #fff8f4">${esc(s.headline||'Your Everyday Escaped. Delivered.')}</div>
<div style="position:absolute;left:190px;right:190px;top:1010px;height:120px;background:#fffaf7;border-radius:999px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(90,40,60,.18)"><div class="url" style="font-size:64px">sweetysspa.com</div></div>
${dots(s)}`;
}
// Carousel explanation slide (what it does / how to use / why buy): same bg as the other slides, logo corner,
// headline, short text (body, points[] or steps[] numbered; max 4 items, ~90 chars each), real photo in an arch, name + price, URL.
function explain(s) {
  const items = s.steps || s.points || [];
  const total = items.join('').length + (s.body||'').length;
  const fs_ = total > 330 ? 28 : total > 250 ? 31 : 34;
  const mark = (i) => s.steps
    ? `<div style="flex:none;width:52px;height:52px;border-radius:50%;background:#e0789a;color:#fff;font-family:Montserrat,sans-serif;font-weight:800;font-size:25px;display:flex;align-items:center;justify-content:center">${i+1}</div>`
    : `<div style="flex:none;width:20px;height:20px;border-radius:50%;background:#e0789a;margin-top:${fs_*0.35}px;box-shadow:0 0 0 6px rgba(224,120,154,.22)"></div>`;
  const list = items.map((t,i)=>`<div style="display:flex;gap:20px;align-items:flex-start;margin-bottom:30px">${mark(i)}<div style="font-family:Montserrat,sans-serif;font-weight:600;font-size:${fs_}px;line-height:1.38;color:#4a2a35;padding-top:${s.steps?8:0}px">${esc(t)}</div></div>`).join('');
  const body = s.body ? `<div style="font-family:Montserrat,sans-serif;font-weight:600;font-size:${fs_+2}px;line-height:1.45;color:#4a2a35;margin-bottom:30px">${esc(s.body)}</div>` : '';
  return `${slideBg(s)}
<div class="logo" style="position:absolute;left:50px;top:44px;width:220px;height:183px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
<div class="kicker xk" style="position:absolute;right:60px;top:70px;text-align:right;text-shadow:0 0 12px #fff8f4">${esc(s.kicker)}</div>
<div class="hl" style="position:absolute;right:60px;top:112px;width:700px;text-align:right;font-style:italic;font-size:54px;line-height:1.1;color:#6b2c45;text-shadow:0 0 18px #fff8f4,0 0 8px #fff8f4">${s.headline}</div>
<div style="position:absolute;left:50px;top:300px;width:600px;height:700px;background:rgba(255,250,248,.92);border-radius:28px;padding:44px 36px 14px 36px">${body}${list}</div>
<div style="position:absolute;left:680px;top:300px;width:350px;height:520px;border-radius:175px 175px 26px 26px;overflow:hidden;border:8px solid #fff;box-shadow:0 14px 40px rgba(90,40,60,.22);background:#fff"><img src="${url(s.photo)}" style="width:100%;height:100%;object-fit:cover;object-position:${s.pos||'center'}"></div>
<div style="position:absolute;left:680px;width:350px;top:845px;height:155px;background:rgba(255,250,248,.92);border-radius:24px;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding:8px 16px;text-align:center">
<div style="font-size:${s.name.length>130?13.5:s.name.length>90?16:s.name.length>50?18:s.name.length>40?22:26}px;line-height:1.2">${esc(s.name)}</div>${priceHtml(s).replace('class="pill"',`class="pill" style="font-size:${s.name.length>130?24:26}px;padding:${s.name.length>130?6:8}px 22px"`)}</div>
<div style="position:absolute;left:50px;right:50px;top:1030px;height:150px;display:flex;align-items:center;justify-content:center;text-align:center;font-style:italic;font-size:36px;line-height:1.2;color:#7a3550;text-shadow:0 0 14px #fff8f4">${s.note ? `<span class="ntx">${esc(s.note)}</span>` : ''}</div>
${dots(s)}
<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:rgba(107,44,69,.94);display:flex;align-items:center;justify-content:center"><div class="url" style="color:#fff">sweetysspa.com</div></div>`;
}
// Informational post: headline, numbered steps, product photo, name + price, logo, URL.
function info(s) {
  const steps = s.steps.map((t,i)=>`<div style="display:flex;gap:22px;align-items:flex-start;margin-bottom:40px"><div style="flex:none;width:58px;height:58px;border-radius:50%;background:#e0789a;color:#fff;font-family:Montserrat,sans-serif;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center">${i+1}</div><div style="font-family:Montserrat,sans-serif;font-weight:600;font-size:29px;line-height:1.4;color:#4a2a35;padding-top:6px">${esc(t)}</div></div>`).join('');
  return `<div class="bg" style="background:#fbf3ee"></div>
<div class="logo" style="position:absolute;right:50px;top:44px;width:230px;height:192px"><img src="${LOGO}" style="object-position:center 40%;transform:scale(1.25)"></div>
<div class="kicker" style="position:absolute;left:60px;top:62px">${esc(s.kicker||'How to use')}</div>
<div style="position:absolute;left:60px;top:105px;width:700px;font-size:56px;line-height:1.08;color:#6b2c45">${s.headline}</div>
<div style="position:absolute;left:60px;top:320px;width:530px">${steps}</div>
<div style="position:absolute;left:620px;top:300px;width:410px;height:540px;border-radius:205px 205px 26px 26px;overflow:hidden;border:8px solid #fff;box-shadow:0 14px 40px rgba(90,40,60,.22);background:#fff"><img src="${url(s.photo)}" style="width:100%;height:100%;object-fit:cover;object-position:${s.pos||'center'}"></div>
<div style="position:absolute;left:620px;width:410px;top:865px;text-align:center"><div style="font-size:30px;line-height:1.2;margin-bottom:14px">${esc(s.name)}</div>${priceHtml(s).replace('class="pill"','class="pill" style="font-size:27px;padding:10px 24px"')}</div>
${s.note ? `<div style="position:absolute;left:60px;right:60px;top:1100px;font-family:Montserrat,sans-serif;font-weight:600;font-size:21px;color:#8a5a6a;text-align:center">${esc(s.note)}</div>` : ''}
<div style="position:absolute;left:0;right:0;bottom:0;height:130px;background:#e9b9c6;display:flex;align-items:center;justify-content:center"><div class="url">sweetysspa.com</div></div>`;
}
const L = { card, arch, split, slide, explain, end, info };
// Holiday theme (Dec 13-28 2026): set "theme":"xmas" on a spec item. Uses bg-xmas-* backgrounds, Christmas-red pill with a
// drawn Santa hat, deep red bars, light snowfall overlay and an optional "save" badge (from the real compare_at price only).
const HAT = `<svg width="62" height="51" viewBox="0 0 78 64" style="position:absolute;left:-34px;top:-24px;transform:rotate(-22deg);filter:drop-shadow(0 3px 4px rgba(0,0,0,.25))"><path d="M8 50 C14 22 34 4 58 8 C66 10 70 22 66 34 C60 24 52 22 46 26 C40 32 38 42 38 50 Z" fill="#c8102e"/><rect x="2" y="44" width="50" height="16" rx="8" fill="#fffaf5"/><circle cx="66" cy="38" r="9" fill="#fffaf5"/></svg>`;
function snow(){ let h='', x=7; for(let i=0;i<70;i++){ x=(x*73+41)%997; const l=(x*13)%1080, t=(x*29+i*37)%1350, r=3+(x%5); h+=`<div style="position:absolute;left:${l}px;top:${t}px;width:${r*2}px;height:${r*2}px;border-radius:50%;background:#fff;opacity:${0.35+(x%4)*0.15};box-shadow:0 0 6px rgba(255,255,255,.8)"></div>`; } return `<div style="position:absolute;inset:0;pointer-events:none">${h}</div>`; }
function xmas(s, html){
  html = html.replace(/rgba\(107,44,69,\.94\)/g,'rgba(150,22,42,.95)').replace(/background:#6b2c45;display:flex/g,'background:#96162a;display:flex').replace(/background:#e9b9c6;display:flex/g,'background:#96162a;display:flex').replace('background:#96162a;display:flex;align-items:center;justify-content:center"><div class="url">','background:#96162a;display:flex;align-items:center;justify-content:center"><div class="url" style="color:#fff">');
  html = html.replace(/rgba\(255,248,244,\.35\)/g,'rgba(255,248,244,.12)');
  html = html.replace(/<div class="pill"([^>]*)>/g, (m,a)=>`<div class="pill xp"${a}>${HAT}`);
  if (s.save) html = html.replace(/(<div class="pill xp[\s\S]*?<\/div>)/, m => `<div style="display:flex;align-items:center;justify-content:center">${m}<div class="save">${esc(s.save)}</div></div>`);
  // snow goes above backgrounds but below content: insert right after the first background block
  const i = html.indexOf('</div>') + 6;
  const panel = s.layout === 'end' ? '<div style="position:absolute;left:110px;right:110px;top:200px;height:990px;background:rgba(255,250,247,.9);border-radius:44px;box-shadow:0 18px 50px rgba(90,30,40,.25)"></div>' : '';
  return html.slice(0,i) + snow() + panel + html.slice(i);
}
const XCSS = `.pill.xp{position:relative;background:#c8102e;box-shadow:0 6px 18px rgba(150,22,42,.35)}.save{display:inline-block;margin-left:14px;vertical-align:middle;background:#d4a843;color:#fff;font-family:Montserrat,sans-serif;font-weight:800;font-size:24px;letter-spacing:1px;padding:8px 18px;border-radius:12px;text-transform:uppercase}.kicker{color:#a3162d}.hl,.xk{width:auto!important;max-width:720px;background:rgba(255,250,247,.9);padding:12px 26px;border-radius:22px;text-shadow:none!important}.hl{margin-top:22px}.pill.xp{margin-top:12px}.chl{background:rgba(255,250,247,.9);padding:6px 30px;border-radius:22px}.ntx{background:rgba(255,250,247,.9);padding:10px 28px;border-radius:20px;text-shadow:none}`;
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const s of spec) {
    const body = s.theme === 'xmas' ? xmas(s, L[s.layout](s)) : L[s.layout](s);
    await p.setContent(`<!doctype html><html><head>${FONTS}<style>${css}${s.theme === 'xmas' ? XCSS : ''}</style></head><body>${body}</body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(outDir, s.out) });
    console.log('built', s.out);
  }
  await b.close();
})();
