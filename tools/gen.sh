#!/bin/zsh
# 1案をcodex(ChatGPT画像生成)で描く: zsh tools/gen.sh <i1..i5|t1..t5> [追加指示]
cd ~/mina-kaidoki-logo-01
n=$1; desc=$(grep "^$n	" tools/concepts.tsv | cut -f3)
if [[ $n == [ipq]* ]]; then KIND="a SQUARE 1024x1024 ICON/SYMBOL with NO text, NO letters at all. It must stay recognizable at 32px as a favicon."; else KIND="a WIDE 1536x1024 WORDMARK (text logo) only, NO icon, NO symbol, nothing but the text. Japanese characters must be drawn with exactly correct standard shapes and stroke counts."; fi
P="BRIEF: Logo for 'かいどき / カイドキ' (kaidoki = 'the right time to buy'), a small web app that watches prices on Amazon, Mercari and Yahoo and lists items that dropped to your target price. App theme color is RED #E0483A (main), accents yellow #f2cb4d and ink #16181d, on white. Use the red as the dominant color.
TASK: Use your built-in image generation tool to create $KIND Background MUST be TRANSPARENT (if truly impossible, pure flat white #FFFFFF). Save it as gen/$n.png.
DESIGN: $desc
Flat vector logo. No gradients, no shadows, no 3D, no glossy, no mockup, no extra text.
$2"
IMG=(); [[ $n == p* ]] && IMG=(-i gen/i4.png); [[ $n == q* ]] && IMG=(-i out/i5.png); [[ $n == s1 ]] && IMG=(-i out/t2.png)
codex exec ${=CODEX_M} --skip-git-repo-check $IMG --sandbox workspace-write "$P" < /dev/null > gen/$n.log 2>&1
ls -la gen/$n.png
