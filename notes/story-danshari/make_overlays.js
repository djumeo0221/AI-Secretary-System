// Renders 1080x1920 transparent caption PNGs for the story video.
const { chromium } = require('playwright');
const path = require('path');
const outDir = process.argv[2];
const fontPath = process.argv[3];
const css = `
@font-face { font-family: 'MR'; src: url('file://${fontPath}'); }
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
body{font-family:'MR','Noto Color Emoji',sans-serif;position:relative}
.cap{position:absolute;left:0;right:0;text-align:center;color:#fff;font-size:96px;line-height:1.25;
  -webkit-text-stroke:14px #1b1b1b;paint-order:stroke fill;letter-spacing:2px;
  filter:drop-shadow(0 8px 14px rgba(0,0,0,.45))}
.emo{-webkit-text-stroke:0}
.badge{position:absolute;top:270px;left:50%;transform:translateX(-50%);white-space:nowrap;
  background:rgba(0,0,0,.55);color:#fff;font-size:44px;padding:16px 36px;border-radius:60px;
  border:3px solid rgba(255,255,255,.85);letter-spacing:1px}
.badge b{color:#7fe3ff;font-weight:normal}
`;
const pages = {
  badge: `<div class="badge"><span class="emo" style="margin-right:14px">👓</span>撮影：<b>VIVE<span style="display:inline-block;width:14px"></span>Eagle</b></div>`,
  t1: `<div class="cap" style="top:520px">さっき部屋を<br>一周してみた</div>`,
  t2: `<div class="cap" style="top:520px">なかなか<br>家に帰れなくて…</div>`,
  t3: `<div class="cap" style="top:500px;color:#ffe14d;font-size:112px">とんでもない<br>ことに。。。<span class="emo">😱</span></div>`,
  t4: `<div class="cap" style="top:640px;font-size:84px">これから</div>
       <div class="cap" style="top:770px;font-size:170px;color:#ff4d6d;-webkit-text-stroke:20px #fff;filter:drop-shadow(0 10px 18px rgba(0,0,0,.6))">断捨離</div>
       <div class="cap" style="top:1000px;font-size:170px;color:#ffe14d;-webkit-text-stroke:20px #1b1b1b">大会</div>
       <div class="cap" style="top:1240px;font-size:96px">開始します！<span class="emo">🔥</span></div>`,
};
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const [name, body] of Object.entries(pages)) {
    await page.setContent(`<html><head><style>${css}</style></head><body>${body}</body></html>`);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    await page.screenshot({ path: path.join(outDir, name + '.png'), omitBackground: true });
  }
  await browser.close();
})();
