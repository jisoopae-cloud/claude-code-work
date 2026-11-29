#!/usr/bin/env bash
# 더블클릭/실행하면 서버를 켜고 브라우저에서 앱을 엽니다 (마이크는 localhost에서만 동작)
cd "$(dirname "$0")"
PORT=8000
URL="http://localhost:$PORT"
(sleep 1; (command -v open >/dev/null && open "$URL") || (command -v xdg-open >/dev/null && xdg-open "$URL")) &
echo "악보 찾기 실행 중: $URL  (종료: Ctrl+C)"
python3 -m http.server "$PORT"
