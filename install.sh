#!/usr/bin/env bash
# Aerogravity에 gemini 스킬을 설치한다 (~/.aerogravity/skills/gemini).
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/skill/gemini"
DEST="$HOME/.aerogravity/skills/gemini"
mkdir -p "$HOME/.aerogravity/skills"
rm -rf "$DEST"
cp -R "$SRC" "$DEST"
echo "설치 완료: $DEST"
if ! command -v agy >/dev/null 2>&1 && [ ! -x "$HOME/.local/bin/agy" ]; then
  echo "경고: agy(Antigravity CLI)를 찾지 못했습니다. README의 '준비물'을 확인하세요."
fi
