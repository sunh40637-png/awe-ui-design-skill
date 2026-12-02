#!/usr/bin/env bash
set -euo pipefail

# Capture 3x Retina (1125x2436) HD PNG previews of all 5 example HTML pages for GitHub README
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
EX_DIR="$REPO_DIR/examples"
OUT_DIR="$EX_DIR/previews"
mkdir -p "$OUT_DIR"

CHROME=""
for candidate in \
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
  "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
  "/Applications/Chromium.app/Contents/MacOS/Chromium"
do
  if [ -x "$candidate" ]; then
    CHROME="$candidate"
    break
  fi
done

if [ -z "$CHROME" ]; then
  echo "❌ 未检测到 Chrome / Edge / Brave 浏览器，请先安装 Chrome 后重试。"
  exit 1
fi

PAGES=(
  "01-city-selector"
  "02-search"
  "03-profile"
  "04-rental-wiki"
  "05-ai-finder"
)

for name in "${PAGES[@]}"; do
  echo "📸 Capturing 3x HD preview: $name.png ..."
  "$CHROME" \
    --headless=new \
    --disable-gpu \
    --hide-scrollbars \
    --window-size=375,812 \
    --force-device-scale-factor=3 \
    --virtual-time-budget=3000 \
    --screenshot="$OUT_DIR/$name.png" \
    "file://$EX_DIR/$name.html?shot=1" >/dev/null 2>&1
done

echo "✅ 全部 5 张 3x 高清预览图已生成到 examples/previews/："
ls -lh "$OUT_DIR"/*.png
