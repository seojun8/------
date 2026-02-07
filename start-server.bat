@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo [운동프로그램] 로컬 서버를 켭니다.
echo 브라우저에서 http://localhost:3000 을 열어주세요.
echo 종료하려면 이 창에서 Ctrl+C 를 누르세요.
echo.
npx serve . -l 3000
pause
