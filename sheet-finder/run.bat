@echo off
cd /d "%~dp0"
start "" http://localhost:8000
echo 악보 찾기 실행 중: http://localhost:8000 (종료: Ctrl+C)
python -m http.server 8000
