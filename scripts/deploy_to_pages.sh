#!/usr/bin/env bash
# wonder_world 게임을 boyinblue.github.io 사이트의 games/ 폴더로 복사한다.
# 게시 주소: https://boyinblue.github.io/games/
#
# 사용법:
#   scripts/deploy_to_pages.sh              # 복사
#   scripts/deploy_to_pages.sh --dry-run    # 무엇이 복사될지 미리 보기
#
# 환경 변수로 경로를 바꿀 수 있다:
#   PAGES_REPO=~/project/boyinblue.github.io DEST_DIR=games scripts/deploy_to_pages.sh
set -euo pipefail

SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PAGES_REPO="${PAGES_REPO:-$SRC_DIR/../boyinblue.github.io}"
DEST_DIR="${DEST_DIR:-games}"
DEST="$PAGES_REPO/$DEST_DIR"

DRY_RUN=""
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN="--dry-run"
fi

if [[ ! -f "$PAGES_REPO/_config.yml" ]]; then
  echo "boyinblue.github.io 저장소를 찾을 수 없습니다: $PAGES_REPO" >&2
  exit 1
fi

mkdir -p "$DEST"

# 게임 실행에 필요한 파일만 복사한다 (허용 목록 방식).
#  - /index.html          : 허브
#  - /<게임>/*.html, *.js, *.svg : 각 게임 폴더 (index.html, 도움말, 썸네일, AllNouns.js 등)
# 제외: noun_word_chain/data/ 원본 사전 데이터(약 1GB), spot_the_difference/photos/ 사진,
#       .git, 문서(md), scripts/
rsync -av --delete $DRY_RUN \
  --include='/index.html' \
  --exclude='/scripts/' \
  --exclude='/*/data/' \
  --exclude='/*/photos/' \
  --include='/*/' \
  --include='/*/*.html' \
  --include='/*/*.js' \
  --include='/*/*.svg' \
  --exclude='*' \
  "$SRC_DIR/" "$DEST/"

echo
echo "복사 완료: $DEST"
echo "게시하려면:"
echo "  cd \"$PAGES_REPO\" && git add \"$DEST_DIR\" && git commit -m \"Update games\" && git push"
