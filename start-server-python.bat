@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo [운동프로그램] Python으로 로컬 서버를 켭니다.
echo.
echo 브라우저에서 아래 주소를 열어주세요:
echo   http://localhost:8080
echo.
echo 종료하려면 이 창에서 Ctrl+C 를 누르세요.
echo.

REM 1) PATH에 있는 python 시도
python -m http.server 8080
if not errorlevel 1 goto :running

REM 2) Windows py 런처 시도
py -m http.server 8080
if not errorlevel 1 goto :running

REM 3) 일반적인 설치 경로에서 Python 찾기
for /d %%D in ("%LocalAppData%\Programs\Python\Python*") do (
  if exist "%%D\python.exe" (
    echo Python을 찾았습니다: %%D
    "%%D\python.exe" -m http.server 8080
    goto :running
  )
)
for /d %%D in ("%ProgramFiles%\Python*") do (
  if exist "%%D\python.exe" (
    echo Python을 찾았습니다: %%D
    "%%D\python.exe" -m http.server 8080
    goto :running
  )
)

echo.
echo 배치 파일에서는 Python을 찾지 못했습니다.
echo.
echo Cursor에서 서버를 켜 보세요:
echo   1. Cursor에서 이 프로젝트 폴더를 연 상태에서
echo   2. 터미널을 엽니다 (Ctrl+^)
echo   3. 아래 명령을 입력합니다:
echo      python -m http.server 8080
echo   4. 브라우저에서 http://localhost:8080 을 엽니다.
echo.
pause
exit /b 1

:running
pause
