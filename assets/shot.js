const { spawn } = require('child_process');
const fs = require('fs');

const EDGE = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const url = process.argv[2];
const out = process.argv[3];
const waitMs = parseInt(process.argv[4] || '1500', 10);
const evalArg = process.argv[5] || '';
const evalJs = evalArg.startsWith('@') ? fs.readFileSync(evalArg.slice(1), 'utf8') : evalArg;
const W = parseInt(process.argv[6] || '1000', 10);
const H = parseInt(process.argv[7] || '760', 10);
const profile = 'C:\\Users\\路LU\\AppData\\Local\\Temp\\gtest\\prof_' + Date.now();

const child = spawn(EDGE, [
  '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
  '--disable-sync', '--disable-extensions', '--disable-background-networking',
  '--remote-debugging-port=9335', '--user-data-dir=' + profile,
  '--window-size=' + W + ',' + H, 'about:blank'
], { stdio: 'ignore' });

const sleep = (ms) => new Promise(r => setTimeout(r, ms));

async function getWs() {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch('http://127.0.0.1:9335/json/list');
      const list = await r.json();
      const page = list.find(t => t.type === 'page' && t.webSocketDebuggerUrl);
      if (page) return page.webSocketDebuggerUrl;
    } catch (e) {}
    await sleep(250);
  }
  throw new Error('no devtools target');
}

(async () => {
  const ws = new WebSocket(await getWs());
  let id = 0; const pending = new Map(); const events = [];
  const send = (m, p) => new Promise((res, rej) => {
    const mid = ++id; pending.set(mid, { res, rej });
    ws.send(JSON.stringify({ id: mid, method: m, params: p || {} }));
  });
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      const p = pending.get(msg.id); pending.delete(msg.id);
      msg.error ? p.rej(new Error(JSON.stringify(msg.error))) : p.res(msg.result);
    } else if (msg.method) events.push(msg.method);
  };
  await new Promise(r => { ws.onopen = r; });
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url });
  for (let i = 0; i < 60 && !events.includes('Page.loadEventFired'); i++) await sleep(100);
  if (evalJs) {
    const r = await send('Runtime.evaluate', { expression: evalJs, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) console.log('EVAL ERR', JSON.stringify(r.exceptionDetails).slice(0, 500));
    else console.log('EVAL:', JSON.stringify(r.result && r.result.value));
  }
  await sleep(waitMs);
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(out, Buffer.from(shot.data, 'base64'));
  console.log('saved', out, Math.round(fs.statSync(out).size / 1024) + 'KB');
  ws.close(); child.kill(); process.exit(0);
})().catch(e => { console.error('ERR', e.message); child.kill(); process.exit(1); });