@echo off
setlocal EnableExtensions
title Frontier
rem Gets Frontier, keeps it up to date, and starts it. Only what changed is downloaded.
rem Characters live in data\saves, and an update never touches them.

set "REPO=https://github.com/Ktarry11/Frontier-RPG.git"
set "GAME=C:\Games\Frontier"

rem ---- git does the updating
where git >nul 2>nul
if errorlevel 1 if exist "%ProgramFiles%\Git\cmd\git.exe" set "PATH=%PATH%;%ProgramFiles%\Git\cmd"
where git >nul 2>nul
if not errorlevel 1 goto have_git
echo Installing Git, which does the updates. Say yes if Windows asks.
winget install --id Git.Git -e --source winget --accept-package-agreements --accept-source-agreements
set "PATH=%PATH%;%ProgramFiles%\Git\cmd;%LocalAppData%\Programs\Git\cmd"
where git >nul 2>nul
if not errorlevel 1 goto have_git
echo.
echo Git didn't install. Get it from https://git-scm.com/download/win and run this again.
pause
exit /b 1
:have_git

if exist "%GAME%\.git\config" goto update

rem ---- the first time
echo.
echo Downloading Frontier into %GAME%
echo It's about 2.5 GB, and it only does this once. Leave this window open.
echo.
if not exist "C:\Games" mkdir "C:\Games"
git -c core.longpaths=true clone --depth 1 --branch main -c core.autocrlf=false -c core.longpaths=true "%REPO%" "%GAME%"
if errorlevel 1 (
  echo.
  echo The download didn't finish. Delete %GAME% if it's there, check the internet, and run this again.
  pause
  exit /b 1
)
copy /Y "%~f0" "%USERPROFILE%\Desktop\Play Frontier.bat" >nul 2>nul

rem ---- find the characters: the newest data\saves on the desktop, in downloads or in documents
echo.
echo Looking for your characters...
set "OLD="
for /f "usebackq delims=" %%S in (`powershell -NoProfile -ExecutionPolicy Bypass -Command "$p = @([Environment]::GetFolderPath('Desktop'), (Join-Path $env:USERPROFILE 'Desktop'), (Join-Path $env:USERPROFILE 'Downloads'), [Environment]::GetFolderPath('MyDocuments')) | Select-Object -Unique; Get-ChildItem -Path $p -Directory -Recurse -Depth 3 -Filter 'saves' -ErrorAction SilentlyContinue | Where-Object { $_.Parent.Name -eq 'data' } | ForEach-Object { Get-ChildItem -Path $_.FullName -Filter '*.json' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 } | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty DirectoryName"`) do set "OLD=%%S"
if defined OLD goto bring
echo I couldn't find any. If you've played before, drag your old game folder onto this window and press Enter.
echo If you haven't, just press Enter.
set /p "OLD=Old folder: "
if not defined OLD goto packages
set "OLD=%OLD:"=%"
set "OLD=%OLD%\data\saves"
if exist "%OLD%" goto bring
echo There are no characters in there, so nothing was copied.
pause
goto packages
:bring
xcopy "%OLD%" "%GAME%\data\saves" /E /I /Y /Q
echo Your characters came over from %OLD%
echo The old folder hasn't been touched. Delete it once you've seen they're all here.
pause
goto packages

rem ---- every time after that
:update
cd /d "%GAME%"
echo Looking for updates...
git fetch --depth 1 origin main
if errorlevel 1 (
  echo Couldn't reach GitHub, so you're playing the version you've got.
  goto play
)
git reset --hard FETCH_HEAD
if errorlevel 1 (
  echo.
  echo The update didn't finish. Close the game if it's open, and run this again.
  pause
  exit /b 1
)

:packages
cd /d "%GAME%"
call rem ---- a Python that already runs the game, else one that can (the picture library isn't made for the very newest Python)
:find_python
set "PY="
for %%C in ("py -3" "python" "py -3.13" "py -3.12" "py -3.11") do if not defined PY call :try_python %%C "import pygame"
for %%C in ("py -3.13" "py -3.12" "py -3.11") do if not defined PY call :try_python %%C "import sys"
if not defined PY call :try_python "python" "import sys; sys.exit(sys.version_info[:2] not in ((3, 11), (3, 12), (3, 13)))"
if defined PY exit /b 0
if defined TRIED exit /b 0
set "TRIED=1"
echo Installing Python, which the game runs on. Say yes if Windows asks.
winget install --id Python.Python.3.13 -e --source winget --accept-package-agreements --accept-source-agreements
set "PATH=%PATH%;%LocalAppData%\Programs\Python\Launcher;%LocalAppData%\Programs\Python\Python313"
goto find_python

:try_python
%~1 -c "%~2" >nul 2>nul
if not errorlevel 1 set "PY=%~1"
exit /b 0

:no_python
echo.
echo Python didn't install. Get 3.13 from https://www.python.org/downloads/ and tick "Add to PATH", then run this again.
pause
exit /b 1
