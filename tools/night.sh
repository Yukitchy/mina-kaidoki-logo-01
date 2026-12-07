#!/bin/zsh
# 12/7 0:05 codex枠復活後: q1-5/s1-5 を描く → 白地なら1回描き直し → 切り出し → 透過検査 → ボード公開
cd ~/mina-kaidoki-logo-01; L=night-result.txt; : > $L
alpha() { python3 -c "
from PIL import Image;import sys;im=Image.open(sys.argv[1]).convert('RGBA');a=im.getchannel('A');h=a.histogram()
print('OK' if a.getpixel((0,0))==0 and h[0]/sum(h)>0.05 else 'NG')" $1 2>/dev/null || echo NG; }
for grp in "q1 q2 q3 q4 q5" "s1 s2 s3 s4 s5"; do
  for n in ${=grp}; do [[ -f gen/$n.png ]] || zsh tools/gen.sh $n & done; wait
done
for n in q1 q2 q3 q4 q5 s1 s2 s3 s4 s5; do
  [[ -f gen/$n.png && $(alpha gen/$n.png) == OK ]] && continue
  [[ -f gen/$n.png ]] && mv gen/$n.png gen/$n-try1.png
  zsh tools/gen.sh $n "IMPORTANT: the previous attempt had a solid white background baked in - that is WRONG. The PNG must have a real alpha channel, everything outside the logo fully transparent."
done
ok=(); for n in q1 q2 q3 q4 q5 s1 s2 s3 s4 s5; do [[ -f gen/$n.png ]] && ok+=$n || echo "$n 生成失敗" >> $L; done
python3 tools/cut.py $ok >> $L 2>&1
for n in $ok; do echo "$n gen=$(alpha gen/$n.png) out=$(alpha out/$n.png)" >> $L; done
[[ ${#ok} -lt 10 ]] && { echo "未完のため公開しない" >> $L; exit 1; }
python3 tools/build.py >> $L && node tools/shot.js >> $L 2>&1; echo "生成完了・目視検収待ち（未公開）" >> $L; exit 0
git add -A && git commit -qm "かいどき 5番の発展5案＋カタカナ文字ロゴ発展5案（ChatGPT画像生成・透過）。784の4番磨き込みはボードから外す" && git push -q >> $L 2>&1 && echo PUBLISHED >> $L
