# python3 tools/build.py → index.html（アイコン×文字ロゴを選んで本番ヘッダーで見るボード）。絵は out/ の透過PNGをそのまま使う
import html, csv
U = 'https://yukitchy.github.io/mina-kaidoki-logo-01/'; E = html.escape
C = {r[0]: r[1] for r in csv.reader(open('tools/concepts.tsv'), delimiter='\t')}
I = [f'i{n}' for n in range(1, 6)]; T = [f't{n}' for n in range(1, 6)]; Q = [f'q{n}' for n in range(1, 6)]; S = [f's{n}' for n in range(1, 6)]
def pick(name, keys, lab):
    return f'<fieldset class="pick"><legend>{lab}</legend>' + ''.join(
        f'<label><input type="radio" name="{name}" value="{k}"{" checked" if k in ("q1", "s1") else ""}><span><img src="out/{k}.png" alt=""><b>{"5-" if k[0] == "q" else "カ-" if k[0] == "s" else ""}{k[1]}</b></span></label>' for k in keys) + '</fieldset>'
HDR = '''<header class="hd"><div class="t"><img class="ic" alt=""><img class="wd" alt="かいどき"></div><p class="sum"><span class="k"><b>3</b>買い時</span><span><b>5</b>あと少し</span><span><b>12</b>監視中</span></p></header>'''
icons = ''.join(f'<figure class="cell"><div class="stage"><img src="out/{k}.png" alt="案{k[1]} {E(C[k])}"></div><figcaption><b>アイコン {k[1]}</b><br>{E(C[k])}<span class="fav"><img src="out/{k}-32.png" width="16" height="16" alt=""><img src="out/{k}-32.png" width="32" height="32" alt="">実寸</span></figcaption></figure>' for k in I)
LK = lambda k, t: f'<div class="lk"><img class="li" src="out/{k}.png" alt=""><img class="lw" src="out/{t}.png" alt="カイドキ"></div>'
polish = ''.join(f'<figure class="cell p"><div class="stage"><img src="out/{k}.png" alt="案5-{k[1]} {E(C[k])}"></div><figcaption><b>5-{k[1]}</b> {E(C[k])}<span class="fav"><img src="out/{k}-32.png" width="16" height="16" alt=""><img src="out/{k}-32.png" width="32" height="32" alt="">実寸</span></figcaption><p class="lkh">カタカナ（文字2）と組んだ形</p>{LK(k, "t2")}</figure>' for k in Q)
kata = ''.join(f'<figure class="cell w"><div class="stage"><img src="out/{k}.png" alt="カタカナ{k[1]} {E(C[k])}"></div><figcaption><b>カ-{k[1]}</b> {E(C[k])}</figcaption><p class="lkh">アイコン5と組んだ形</p>{LK("i5", k)}</figure>' for k in S)
words = ''.join(f'<figure class="cell w"><div class="stage"><img src="out/{k}.png" alt="文字ロゴ{k[1]} {E(C[k])}"></div><figcaption><b>文字 {k[1]}</b><br>{E(C[k])}</figcaption></figure>' for k in T)
CSS = '''*{box-sizing:border-box;margin:0}body{font:15px/1.7 "Hiragino Sans","Noto Sans JP",system-ui,sans-serif;color:#16181d;background:#f4f6f7}
.wrap{max-width:1120px;margin:0 auto;padding:56px 24px 96px}h1{font-size:28px;font-weight:800;word-break:keep-all}h2{font-size:20px;margin:56px 0 16px}.lead{color:#5b6570;margin:8px 0 32px;max-width:44em}
.pick{border:0;padding:0;margin:0 0 16px}.pick legend{font-size:13px;font-weight:700;color:#5b6570;margin-bottom:8px}.pick{display:grid;grid-template-columns:repeat(5,max-content);gap:8px}.pick+.pick{grid-template-columns:repeat(5,max-content)}
.pick input{position:absolute;opacity:0}.pick span{display:flex;align-items:center;gap:8px;height:56px;padding:0 14px;border:1px solid #e3e8ea;border-radius:10px;background:#fff;cursor:pointer}
.pick img{height:32px;max-width:96px;object-fit:contain}.pick b{font-size:13px;color:#5b6570}.pick input:checked+span{border-color:#0097a0;box-shadow:0 0 0 2px #0097a0}.pick input:focus-visible+span{outline:2px solid #16181d;outline-offset:2px}
.frames{display:grid;grid-template-columns:390px minmax(0,1fr);gap:24px;align-items:start;margin-top:8px}.lbl{font-size:12px;color:#5b6570;margin-bottom:6px}
.fr{background:#fff;border:1px solid #e3e8ea;border-radius:12px;overflow:hidden}.fr.pc{overflow-x:auto}.fr.pc .in{width:760px;margin:0 auto}
.hd{padding:18px 16px 16px}.hd .t{display:flex;align-items:center;gap:10px}.hd .ic{height:32px;width:32px;object-fit:contain}.hd .wd{height:24px;max-width:220px;object-fit:contain;object-position:left}
.sum{display:flex;gap:18px;margin-top:12px;font-size:12px;color:#5b6570;font-weight:700}.sum b{font:800 24px/1 Archivo,"Helvetica Neue",sans-serif;color:#16181d;margin-right:4px}.sum .k b{color:#0097a0}
.grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}.grid.w{grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}
.cell{background:#fff;border:1px solid #e3e8ea;border-radius:12px;padding:16px}.stage{display:grid;place-items:center;aspect-ratio:1;background:repeating-conic-gradient(#f4f6f7 0 25%,#fff 0 50%) 0 0/16px 16px;border-radius:8px}
.w .stage{aspect-ratio:auto;height:140px;padding:16px}.stage img{max-width:84%;max-height:84%;object-fit:contain}.w .stage img{max-height:72px}
figcaption{font-size:13px;color:#5b6570;margin-top:10px}figcaption b{color:#16181d}.fav{display:flex;align-items:center;gap:8px;margin-top:6px;font-size:12px}
.grid.pg{grid-template-columns:repeat(3,minmax(0,1fr))}.lkh{font-size:12px;color:#5b6570;margin-top:10px}.lk{display:flex;align-items:center;gap:8px;margin-top:4px}.lk .li{height:32px;width:32px;object-fit:contain}.lk .lw{height:24px;max-width:180px;object-fit:contain;object-position:left}
.note{font-size:13px;color:#5b6570;margin-top:8px}
@media(max-width:860px){.grid.pg{grid-template-columns:minmax(0,1fr)}.grid.pg .cell{display:block}.frames{grid-template-columns:minmax(0,1fr)}.frames>div+div{display:none}.grid{grid-template-columns:minmax(0,1fr)}.grid:not(.w) .cell{display:grid;grid-template-columns:112px minmax(0,1fr);gap:16px;align-items:center}.grid:not(.w) figcaption{margin:0}.pick{grid-template-columns:repeat(5,minmax(0,1fr))}.pick span{justify-content:center;padding:0 6px;gap:4px}.pick img{max-width:100%}.pick b{display:none}.pick:last-of-type{grid-template-columns:repeat(2,minmax(0,1fr))}.wrap{padding:32px 16px 64px}}'''
D = '買い時ウォッチの新しい名前「かいどき」。アイコン5番とカタカナ文字ロゴをChatGPTで発展させた各5案と、前回のアイコン5案と文字ロゴ5案（ひらがな・カタカナ）を、本番のヘッダーに入れて組み合わせを見比べるボード。'
open('index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>かいどき ロゴ 5番とカタカナの発展案</title><meta name="description" content="{D}"><meta property="og:title" content="かいどき ロゴ 5番とカタカナの発展案"><meta property="og:description" content="{D}">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}out/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="out/q1-32.png"><style>{CSS}</style></head><body><div class="wrap">
<h1>かいどき<wbr> ロゴ<wbr> 5番とカタカナの発展案</h1><p class="lead">アイコンと文字ロゴを1つずつ選ぶと、本番（買い時ウォッチ）と同じ寸法のヘッダーに入ります。絵はすべてChatGPTの画像生成で描き、透過で切り出しています。</p>
{pick("ic", Q + I, "アイコン（5-1〜5-5＝今回／1〜5＝前回）")}{pick("wd", S + T, "文字ロゴ（カ-1〜カ-5＝今回のカタカナ／1〜5＝前回）")}
<div class="frames"><div><p class="lbl">スマホ幅 390px</p><div class="fr sp">{HDR}</div></div><div><p class="lbl">PC幅（本文760px）</p><div class="fr pc"><div class="in">{HDR}</div></div></div></div>
<h2>アイコン5の発展5案</h2><p class="lead">「谷底の黄色い点＝買う瞬間」は残し、入れ物と見せ方を変えた5案です。元の5番の画像をChatGPTに渡して描かせました。左上が元の5番です。</p><div class="grid pg"><figure class="cell p"><div class="stage"><img src="out/i5.png" alt="元の5番"></div><figcaption><b>元の5番</b> 底を打った瞬間の点<span class="fav"><img src="out/i5-32.png" width="16" height="16" alt=""><img src="out/i5-32.png" width="32" height="32" alt="">実寸</span></figcaption><p class="lkh">カタカナ（文字2）と組んだ形</p>{LK("i5", "t2")}</figure>{polish}</div>
<h2>カタカナ文字ロゴの発展5案</h2><p class="lead">文字2（カタカナの太い角ゴシック）を土台に、組み方とモチーフの絡め方を変えた5案です。元の文字2の画像をChatGPTに渡して描かせました。</p><div class="grid w"><figure class="cell w"><div class="stage"><img src="out/t2.png" alt="元の文字2"></div><figcaption><b>元の文字2</b> カタカナ 太い角ゴシック</figcaption><p class="lkh">アイコン5と組んだ形</p>{LK("i5", "t2")}</figure>{kata}</div>
<h2>前回のアイコン5案</h2><div class="grid">{icons}</div>
<h2>文字ロゴ5案</h2><div class="grid w">{words}</div>
<p class="note">市松模様は透明の部分です。本番にはまだ入れていません。</p></div>
<script>const f=()=>{{const i=document.querySelector('[name=ic]:checked').value,w=document.querySelector('[name=wd]:checked').value;document.querySelectorAll('.hd .ic').forEach(e=>e.src='out/'+i+'.png');document.querySelectorAll('.hd .wd').forEach(e=>e.src='out/'+w+'.png')}};document.querySelectorAll('.pick input').forEach(e=>e.onchange=f);f()</script></body></html>''')
print('built')
