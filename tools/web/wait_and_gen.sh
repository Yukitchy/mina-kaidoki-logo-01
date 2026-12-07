#!/bin/zsh
# ふだんのChromeでChatGPTにログインされるまで20秒おきに見張り→7案生成→切り出し→ビルド
cd ~/mina-kaidoki-logo-01
until [[ $(osascript /Users/yuki/mina-kaidoki-logo-01/tools/web/cgpt.applescript "!!document.querySelector('.ProseMirror')") == true ]]; do sleep 20; done
echo "LOGIN $(date +%H:%M)"
node tools/web/gen_as.mjs q3 q4 q5 s2 s3 s4 s5
