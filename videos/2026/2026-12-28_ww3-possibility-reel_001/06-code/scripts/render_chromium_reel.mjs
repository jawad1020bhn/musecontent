import fs from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "../..");
const OUT_FINAL = path.join(ROOT, "07-renders/final/ww3-possibility-reel_chromium_v002.mp4");
const OUT_PUB = path.join(ROOT, "09-publish/final.mp4");
const OUT_COVER = path.join(ROOT, "09-publish/cover.jpg");
const OUT_SHEET = path.join(ROOT, "08-qa/contact-sheet.png");

const W = 1080;
const H = 1920;
const FPS = 24;
const TOTAL_DUR = 15.0;
const TOTAL_FRAMES = Math.round(TOTAL_DUR * FPS);

const SCENES = [
  { id: 1, start: 0.0, end: 2.4, type: "map" },
  { id: 2, start: 2.4, end: 4.6, type: "counter" },
  { id: 3, start: 4.6, end: 7.2, type: "bar-chart" },
  { id: 4, start: 7.2, end: 9.8, type: "clock-gauge" },
  { id: 5, start: 9.8, end: 12.6, type: "flashpoints" },
  { id: 6, start: 12.6, end: 15.0, type: "kinetic-title" },
];

const HTML = `<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  *{box-sizing:border-box;margin:0;padding:0}
  body{
    width:1080px;height:1920px;overflow:hidden;position:relative;
    background:radial-gradient(circle at 52% 40%,#152236 0%,#080c14 70%);
    color:#f4f7fb;font-family:Arial,Helvetica,sans-serif;
  }
  .grid{
    position:absolute;inset:0;
    background-image:linear-gradient(rgba(90,200,250,.055) 1px,transparent 1px),
                     linear-gradient(90deg,rgba(90,200,250,.055) 1px,transparent 1px);
    background-size:72px 72px;
  }
  .top{
    position:absolute;top:86px;left:72px;right:72px;display:flex;
    justify-content:space-between;font-size:22px;letter-spacing:4px;
    color:#8ba0bd;font-weight:800;z-index:20;
  }
  .scene{position:absolute;inset:0;display:none;padding:170px 72px 150px;}
  .scene.active{display:block;}
  .badge{
    display:inline-block;background:#ff3b30;color:#080c14;
    padding:11px 22px;font-size:24px;font-weight:900;letter-spacing:3px;
  }
  .h1{font-size:88px;line-height:1.02;font-weight:900;letter-spacing:-2px;margin-top:26px;}
  .sub{font-size:32px;color:#9cb0ca;margin-top:18px;line-height:1.35;}
  .panel{
    margin-top:46px;background:rgba(15,22,34,.88);border:1px solid rgba(90,200,250,.22);
    border-radius:20px;padding:38px;
  }
  .bar-row{display:flex;align-items:center;margin:22px 0;gap:18px;}
  .bar-name{width:150px;font-size:26px;font-weight:700;color:#dbe4f0;}
  .bar-track{flex:1;height:38px;background:#1d2638;border-radius:8px;overflow:hidden;}
  .bar-fill{height:100%;border-radius:8px;}
  .bar-val{width:120px;text-align:right;font-size:26px;font-weight:800;color:#fff;}
  .prog-wrap{
    position:absolute;bottom:108px;left:72px;right:72px;height:10px;
    background:rgba(255,255,255,.12);border-radius:5px;overflow:hidden;z-index:20;
  }
  .prog-fill{height:100%;background:#ff3b30;width:0%;}
  .footer{
    position:absolute;bottom:56px;left:72px;right:72px;display:flex;
    justify-content:space-between;font-size:20px;color:#627793;letter-spacing:2px;z-index:20;
  }
</style>
</head>
<body>
<div class="grid"></div>
<div class="top"><span>WORLD RISK BRIEF // 2026</span><span id="scene-idx" style="color:#ff3b30">01 / 06</span></div>

<!-- SCENE 1: MAP -->
<div id="s1" class="scene">
  <svg id="s1-map" viewBox="0 0 1080 680" width="1080" height="680" style="position:absolute;left:0;top:300px;transform-origin:55% 42%">
    <defs><radialGradient id="g1"><stop offset="0%" stop-color="#ff3b30" stop-opacity="1"/><stop offset="50%" stop-color="#ff3b30" stop-opacity="0.3"/><stop offset="100%" stop-color="#ff3b30" stop-opacity="0"/></radialGradient></defs>
    <g fill="#1c2b40" stroke="#314a6b" stroke-width="1.8">
      <path d="M90,170 L180,120 L270,150 L290,220 L240,260 L160,250 L110,210 Z"/>
      <path d="M230,290 L300,320 L315,430 L270,510 L235,470 L215,360 Z"/>
      <path d="M470,130 L590,105 L680,150 L640,225 L520,230 L470,185 Z"/>
      <path d="M510,250 L620,255 L655,360 L600,475 L540,470 L500,350 Z"/>
      <path d="M645,175 L820,145 L910,205 L885,305 L780,335 L680,295 L640,235 Z"/>
      <path d="M830,410 L925,405 L955,475 L895,515 L830,480 Z"/>
    </g>
    <circle id="n1" cx="605" cy="195" r="85" fill="url(#g1)"/>
    <circle cx="605" cy="195" r="11" fill="#ff3b30"/>
    <circle id="n2" cx="645" cy="270" r="90" fill="url(#g1)"/>
    <circle cx="645" cy="270" r="12" fill="#ff3b30"/>
    <circle id="n3" cx="855" cy="255" r="78" fill="url(#g1)"/>
    <circle cx="855" cy="255" r="10" fill="#ff9f0a"/>
  </svg>
  <div style="position:absolute;left:72px;right:72px;top:1140px">
    <div class="badge">LIVE ESCALATION</div>
    <div class="h1">HOW CLOSE<br>TO WW3?</div>
    <div class="sub">No talking. Just verified global risk signals.</div>
  </div>
</div>

<!-- SCENE 2: COUNTER -->
<div id="s2" class="scene">
  <div class="badge" style="background:#5ac8fa">UCDP RECORD</div>
  <div class="h1" style="font-size:210px;color:#5ac8fa;margin-top:50px" id="s2-num">0</div>
  <div class="h1" style="font-size:70px;margin-top:8px">STATE-BASED CONFLICTS</div>
  <div class="sub">59 in 2023 → 61 in 2024 → <strong style="color:#fff">65 in 2025</strong> (highest since 1946).</div>
  <div class="panel">
    <svg viewBox="0 0 860 320" width="860" height="320">
      <line x1="40" y1="270" x2="820" y2="270" stroke="#2a3a52" stroke-width="2"/>
      <line x1="40" y1="150" x2="820" y2="150" stroke="#2a3a52" stroke-width="1" stroke-dasharray="6 6"/>
      <polyline id="s2-line" points="60,235 240,235 420,175 600,120 790,50"
        fill="none" stroke="#5ac8fa" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"
        stroke-dasharray="900" stroke-dashoffset="900"/>
      <circle cx="60" cy="235" r="10" fill="#5ac8fa"/><text x="35" y="305" fill="#8ba0bd" font-size="22">2020</text>
      <circle cx="240" cy="235" r="10" fill="#5ac8fa"/><text x="215" y="305" fill="#8ba0bd" font-size="22">2022</text>
      <circle cx="420" cy="175" r="12" fill="#ff9f0a"/><text x="395" y="305" fill="#8ba0bd" font-size="22">2023 (59)</text>
      <circle cx="600" cy="120" r="12" fill="#ff9f0a"/><text x="575" y="305" fill="#8ba0bd" font-size="22">2024 (61)</text>
      <circle cx="790" cy="50" r="16" fill="#ff3b30"/><text x="735" y="305" fill="#ff453a" font-size="22" font-weight="700">2025 (65)</text>
    </svg>
  </div>
</div>

<!-- SCENE 3: BAR CHART -->
<div id="s3" class="scene">
  <div class="badge" style="background:#ff9f0a">SIPRI 2023</div>
  <div class="h1" style="font-size:138px;color:#ff9f0a;margin-top:34px" id="s3-tot">$0B</div>
  <div class="sub">Global military expenditure (+6.8% real, record high).</div>
  <div class="panel">
    <div class="bar-row"><div class="bar-name">USA</div><div class="bar-track"><div id="b1" class="bar-fill" style="background:#ff3b30;width:0%"></div></div><div class="bar-val">$916B</div></div>
    <div class="bar-row"><div class="bar-name">China</div><div class="bar-track"><div id="b2" class="bar-fill" style="background:#ff9f0a;width:0%"></div></div><div class="bar-val">$296B</div></div>
    <div class="bar-row"><div class="bar-name">Russia</div><div class="bar-track"><div id="b3" class="bar-fill" style="background:#ff6961;width:0%"></div></div><div class="bar-val">$109B</div></div>
    <div class="bar-row"><div class="bar-name">India</div><div class="bar-track"><div id="b4" class="bar-fill" style="background:#5ac8fa;width:0%"></div></div><div class="bar-val">$83.6B</div></div>
    <div class="bar-row"><div class="bar-name">Ukraine</div><div class="bar-track"><div id="b5" class="bar-fill" style="background:#ffd60a;width:0%"></div></div><div class="bar-val">$64.8B</div></div>
  </div>
</div>

<!-- SCENE 4: DOOMSDAY CLOCK -->
<div id="s4" class="scene" style="text-align:center">
  <div class="badge">DOOMSDAY CLOCK</div>
  <svg viewBox="0 0 600 600" width="560" height="560" style="margin:64px auto 10px;display:block">
    <circle cx="300" cy="300" r="240" fill="none" stroke="#1f2c40" stroke-width="28"/>
    <path d="M300,60 A240,240 0 0,0 130,130" fill="none" stroke="#ff3b30" stroke-width="28" stroke-linecap="round"/>
    <line x1="300" y1="300" x2="300" y2="95" stroke="#ffffff" stroke-width="14" stroke-linecap="round"/>
    <g id="s4-hand" style="transform-origin:300px 300px">
      <line x1="300" y1="300" x2="300" y2="105" stroke="#ff3b30" stroke-width="12" stroke-linecap="round"/>
    </g>
    <circle cx="300" cy="300" r="22" fill="#ff3b30"/>
  </svg>
  <div id="s4-sec" class="h1" style="font-size:164px;color:#ff3b30;margin-top:16px">100s</div>
  <div class="sub" style="font-size:38px">Moved from 90s (2023–24) to <strong style="color:#fff">89s</strong> in 2025 — closest ever.</div>
</div>

<!-- SCENE 5: FLASHPOINTS -->
<div id="s5" class="scene">
  <div class="badge" style="background:#ff9f0a">3 FLASHPOINTS</div>
  <svg viewBox="0 0 1080 620" width="1080" height="620" style="position:absolute;left:0;top:360px">
    <defs><radialGradient id="g5"><stop offset="0%" stop-color="#ff3b30" stop-opacity="1"/><stop offset="55%" stop-color="#ff3b30" stop-opacity="0.28"/><stop offset="100%" stop-color="#ff3b30" stop-opacity="0"/></radialGradient></defs>
    <g fill="#1a273b" stroke="#2f4766" stroke-width="1.6">
      <path d="M90,170 L180,120 L270,150 L290,220 L240,260 L160,250 L110,210 Z"/>
      <path d="M230,290 L300,320 L315,430 L270,510 L235,470 L215,360 Z"/>
      <path d="M470,130 L590,105 L680,150 L640,225 L520,230 L470,185 Z"/>
      <path d="M510,250 L620,255 L655,360 L600,475 L540,470 L500,350 Z"/>
      <path d="M645,175 L820,145 L910,205 L885,305 L780,335 L680,295 L640,235 Z"/>
      <path d="M830,410 L925,405 L955,475 L895,515 L830,480 Z"/>
    </g>
    <path id="arc1" d="M605,195 Q625,245 645,270" fill="none" stroke="#ff9f0a" stroke-width="4" stroke-dasharray="8 8" opacity="0"/>
    <path id="arc2" d="M645,270 Q760,240 855,255" fill="none" stroke="#ff3b30" stroke-width="4" stroke-dasharray="8 8" opacity="0"/>
    <g id="fp1" opacity="0"><circle cx="605" cy="195" r="82" fill="url(#g5)"/><circle cx="605" cy="195" r="12" fill="#ff3b30"/><text x="515" y="150" fill="#fff" font-size="24" font-weight="800">E. EUROPE</text></g>
    <g id="fp2" opacity="0"><circle cx="645" cy="270" r="90" fill="url(#g5)"/><circle cx="645" cy="270" r="12" fill="#ff3b30"/><text x="560" y="340" fill="#fff" font-size="24" font-weight="800">MIDDLE EAST</text></g>
    <g id="fp3" opacity="0"><circle cx="855" cy="255" r="82" fill="url(#g5)"/><circle cx="855" cy="255" r="12" fill="#ff9f0a"/><text x="765" y="210" fill="#ffd60a" font-size="24" font-weight="800">INDO-PACIFIC</text></g>
  </svg>
  <div style="position:absolute;left:72px;right:72px;top:1140px">
    <div class="h1">REGIONAL WARS.<br>GLOBAL RISK.</div>
    <div class="sub">Eastern Europe • Middle East • Indo-Pacific</div>
  </div>
</div>

<!-- SCENE 6: VERDICT -->
<div id="s6" class="scene" style="text-align:center">
  <div style="margin-top:410px">
    <div class="badge" style="background:#5ac8fa">THE VERDICT</div>
    <div class="h1" id="s6-title" style="font-size:96px;margin-top:40px">DETERRENCE<br>IS HOLDING.<br><span style="color:#ff3b30">FOR NOW.</span></div>
    <div class="sub" style="margin-top:42px;font-size:34px">8 interstate conflicts in 2025 — highest since 1946.</div>
  </div>
</div>

<div class="prog-wrap"><div id="prog" class="prog-fill"></div></div>
<div class="footer"><span>SOURCES: UCDP • SIPRI • BULLETIN</span><span id="tc">T+00.0s</span></div>

<script>
const easeOut = t => 1 - Math.pow(1 - Math.max(0, Math.min(1, t)), 3);
window.renderAt = function(t, sIdx, tLocal, dur) {
  for (let i = 1; i <= 6; i++) {
    document.getElementById("s" + i).className = (i === sIdx + 1) ? "scene active" : "scene";
  }
  document.getElementById("scene-idx").textContent = "0" + (sIdx + 1) + " / 06";
  document.getElementById("prog").style.width = ((t / ${TOTAL_DUR}) * 100).toFixed(2) + "%";
  document.getElementById("tc").textContent = "T+" + t.toFixed(1).padStart(4, "0") + "s";
  const p = easeOut(tLocal / Math.max(0.1, dur * 0.75));

  if (sIdx === 0) {
    const sc = 1 + tLocal * 0.04;
    document.getElementById("s1-map").style.transform = "scale(" + sc.toFixed(3) + ")";
    const pulse = 1 + 0.16 * Math.sin(t * 7);
    document.getElementById("n1").setAttribute("r", (80 * pulse).toFixed(1));
    document.getElementById("n2").setAttribute("r", (88 * (1 + 0.14 * Math.sin(t * 6 + 1))).toFixed(1));
    document.getElementById("n3").setAttribute("r", (74 * (1 + 0.18 * Math.sin(t * 8 + 2))).toFixed(1));
  }
  if (sIdx === 1) {
    document.getElementById("s2-num").textContent = Math.round(65 * p);
    document.getElementById("s2-line").style.strokeDashoffset = (900 * (1 - p)).toFixed(1);
  }
  if (sIdx === 2) {
    document.getElementById("s3-tot").textContent = "$" + Math.round(2443 * p).toLocaleString() + "B";
    document.getElementById("b1").style.width = (100 * p).toFixed(1) + "%";
    document.getElementById("b2").style.width = (32.3 * p).toFixed(1) + "%";
    document.getElementById("b3").style.width = (11.9 * p).toFixed(1) + "%";
    document.getElementById("b4").style.width = (9.1 * p).toFixed(1) + "%";
    document.getElementById("b5").style.width = (7.1 * p).toFixed(1) + "%";
  }
  if (sIdx === 3) {
    const sec = Math.round(100 - 11 * p);
    document.getElementById("s4-sec").textContent = sec + "s";
    const deg = -26 + 16 * p;
    document.getElementById("s4-hand").style.transform = "rotate(" + deg.toFixed(2) + "deg)";
  }
  if (sIdx === 4) {
    document.getElementById("fp1").setAttribute("opacity", easeOut(tLocal / 0.45).toFixed(2));
    document.getElementById("arc1").setAttribute("opacity", easeOut((tLocal - 0.5) / 0.45).toFixed(2));
    document.getElementById("fp2").setAttribute("opacity", easeOut((tLocal - 0.7) / 0.45).toFixed(2));
    document.getElementById("arc2").setAttribute("opacity", easeOut((tLocal - 1.2) / 0.45).toFixed(2));
    document.getElementById("fp3").setAttribute("opacity", easeOut((tLocal - 1.4) / 0.45).toFixed(2));
  }
  if (sIdx === 5) {
    const sc = 0.94 + 0.06 * p;
    document.getElementById("s6-title").style.transform = "scale(" + sc.toFixed(3) + ")";
  }
};
</script>
</body>
</html>`;

async function main() {
  const pkgReq = createRequire("/tmp/chromium-bin/package.json");
  const chromium = (await import(pkgReq.resolve("@sparticuz/chromium"))).default;
  const puppeteer = (await import(pkgReq.resolve("puppeteer-core"))).default;

  fs.mkdirSync(path.dirname(OUT_FINAL), { recursive: true });
  fs.mkdirSync(path.dirname(OUT_PUB), { recursive: true });
  fs.mkdirSync(path.dirname(OUT_SHEET), { recursive: true });

  const browser = await puppeteer.launch({
    args: [...chromium.args, "--no-sandbox", "--disable-setuid-sandbox", "--no-zygote"],
    executablePath: await chromium.executablePath(),
    headless: chromium.headless,
    defaultViewport: { width: W, height: H },
  });
  const page = await browser.newPage();
  await page.setContent(HTML, { waitUntil: "domcontentloaded" });

  const ff = spawn("ffmpeg", [
    "-y",
    "-f", "image2pipe", "-vcodec", "mjpeg", "-r", String(FPS), "-i", "-",
    "-an",
    "-c:v", "libx264", "-preset", "medium", "-crf", "20",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart",
    OUT_FINAL,
  ]);
  ff.stderr.on("data", () => {});

  const sampleTimes = SCENES.map((s) => s.start + (s.end - s.start) * 0.72);
  let sampleIdx = 0;

  for (let f = 0; f < TOTAL_FRAMES; f++) {
    const t = f / FPS;
    const sIdx = SCENES.findIndex((s) => t >= s.start && t < s.end);
    const idx = sIdx >= 0 ? sIdx : SCENES.length - 1;
    const sc = SCENES[idx];
    await page.evaluate((t, idx, tl, d) => window.renderAt(t, idx, tl, d), t, idx, t - sc.start, sc.end - sc.start);
    const buf = await page.screenshot({ type: "jpeg", quality: 92 });
    ff.stdin.write(buf);

    if (sampleIdx < sampleTimes.length && t >= sampleTimes[sampleIdx]) {
      const samplePath = path.join(ROOT, `07-renders/frames/scene_0${sampleIdx + 1}.jpg`);
      fs.mkdirSync(path.dirname(samplePath), { recursive: true });
      fs.writeFileSync(samplePath, buf);
      if (sampleIdx === 0) fs.writeFileSync(OUT_COVER, buf);
      sampleIdx++;
    }
  }

  ff.stdin.end();
  await new Promise((res, rej) => ff.on("close", (code) => (code === 0 ? res() : rej(new Error("ffmpeg exit " + code)))));
  await browser.close();

  fs.copyFileSync(OUT_FINAL, OUT_PUB);
  console.log(`CHROMIUM RENDER COMPLETE: ${OUT_FINAL} (${TOTAL_FRAMES} frames, ${TOTAL_DUR}s)`);
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
