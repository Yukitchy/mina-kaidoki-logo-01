// node tools/web/gen_web.mjs q3 q4 ... : 専用Chrome(9400)のChatGPTで1案ずつ描き gen/<n>.png に保存（生CDP）
import fs from 'fs'; const H = 'http://127.0.0.1:9400', D = process.env.HOME + '/mina-kaidoki-logo-01';
const C = Object.fromEntries(fs.readFileSync(D + '/tools/concepts.tsv', 'utf8').trim().split('\n').map(l => l.split('\t')).map(([k, , d]) => [k, d]));
const brief = n => `Logo for a Japanese web app named カイドキ (kaidoki = 'the right time to buy'). It watches prices on Amazon, Mercari and Yahoo and lists items that dropped to your target price. Theme color is RED #E0483A (dominant), accents yellow #f2cb4d and ink #16181d, used on a white page. Create ${n[0] === 'q' ? 'a SQUARE 1024x1024 icon with NO letters at all, recognizable at 32px' : 'a WIDE 1536x1024 wordmark (text only, no icon); the Japanese katakana must have exactly correct standard shapes and stroke counts'}. Flat vector logo only: no gradients, no shadows, no 3D, no texture, no noise, no mockup, no extra text. TRANSPARENT background (real alpha), nothing outside the logo. DESIGN: ${C[n].replace(/REINTERPRET the attached logo \(keep[^)]*\)\.\s*/, '')}`;
let tgt = (await (await fetch(H + '/json/list')).json()).find(x => x.type === 'page' && x.url.includes('chatgpt.com'));
tgt ??= await (await fetch(H + '/json/new?https://chatgpt.com/', {method: 'PUT'})).json();
const ws = new WebSocket(tgt.webSocketDebuggerUrl); let id = 0; const P = {};
ws.onmessage = e => { const m = JSON.parse(e.data); P[m.id]?.(m); };
const send = (method, params = {}) => new Promise(r => { P[++id] = r; ws.send(JSON.stringify({id, method, params})); });
const ev = async x => (await send('Runtime.evaluate', {expression: x, awaitPromise: true, returnByValue: true})).result?.result?.value;
const sleep = ms => new Promise(r => setTimeout(r, ms));
await new Promise(r => ws.onopen = r); await send('Page.enable');
for (const n of process.argv.slice(2)) {
  await send('Page.navigate', {url: 'https://chatgpt.com/'}); await sleep(7000);
  if (!await ev(`!!document.querySelector('.ProseMirror') && !document.querySelector('[data-testid=login-button]')`)) { console.log('NOLOGIN'); process.exit(2); }
  await ev(`(()=>{const e=document.querySelector('.ProseMirror');e.focus();document.execCommand('insertText',false,${JSON.stringify(brief(n))})})()`); await sleep(1500);
  await ev(`(document.querySelector('button[aria-label="Send prompt"],button[aria-label="Send"],#composer-submit-button')||{click(){}}).click()`);
  let ok = false;
  for (let t = 0; t < 60 && !ok; t++) { await sleep(5000); ok = await ev(`!!document.querySelector('img[alt^="Generated image"]') && !document.querySelector('button[aria-label*="Stop"]')`); }
  if (!ok) { console.log(n, 'TIMEOUT', await ev(`document.querySelector('main')?.innerText.slice(-300)`)); continue; }
  await sleep(4000);
  const b64 = await ev(`(async()=>{const im=[...document.querySelectorAll('img[alt^="Generated image"]')].pop();im.scrollIntoView();const b=await (await fetch(im.src)).blob();const u=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)})()`);
  fs.writeFileSync(`${D}/gen/${n}.png`, Buffer.from(b64, 'base64')); console.log(n, 'saved', b64.length);
}
ws.close(); process.exit(0);
