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

rem ---- is this the first time? Not if there's a character in there already.
set "FIRST=1"
if exist "%GAME%\.git\frontier_ready" set "FIRST="
if exist "%GAME%\data\saves\*.json" set "FIRST="
if not exist "%GAME%" mkdir "%GAME%"
cd /d "%GAME%"
if errorlevel 1 (
  echo Couldn't make %GAME%. Send Kyle a picture of this window.
  pause
  exit /b 1
)

rem ---- the game comes in small pieces, so a bad connection only costs the piece it was on (Kyle, 1 Jan 2027: it died a third of the way in)
if defined FIRST (
  echo.
  echo Downloading Frontier into %GAME%
  echo It's about 2.2 GB, in small pieces. If the internet drops, it waits and tries again.
  echo You can close this window and run it again later. It carries on from where it was.
  echo.
) else (
  echo Looking for updates...
)
if not exist ".git\config" git init -q .
git config core.longpaths true
git config core.autocrlf false
git config gc.auto 0
git config maintenance.auto false
git config http.version HTTP/1.1
git config http.lowSpeedLimit 1000
git config http.lowSpeedTime 60
git config remote.origin.url "%REPO%"
git config remote.origin.promisor true
git config remote.origin.partialclonefilter blob:none
git config extensions.partialClone origin
git config core.repositoryformatversion 1

set "TRIES=0"
:get_list
git fetch -q --depth 1 --filter=blob:none --no-tags origin main
if not errorlevel 1 goto got_list
set /a TRIES+=1
if not defined FIRST if %TRIES% GEQ 2 (
  echo Couldn't reach GitHub, so you're playing the version you've got.
  goto play
)
if %TRIES% GEQ 40 goto gave_up
echo The internet dropped. Trying again in 15 seconds.
ping -n 16 127.0.0.1 >nul
goto get_list

:got_list
set "TRIES=0"
git rev-parse FETCH_HEAD > ".git\frontier_want"
set /p WANT=<".git\frontier_want"
:make_pieces
if exist ".git\pieces" rmdir /s /q ".git\pieces"
mkdir ".git\pieces"
git rev-list --objects --missing=print %WANT% > ".git\frontier_list"
if errorlevel 1 goto broken
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; $d=(Get-Location).ProviderPath+'\.git\'; $m=@([IO.File]::ReadAllLines($d+'frontier_list') | Where-Object {$_.StartsWith('?')} | ForEach-Object {$_.Substring(1)}); $n=[int][Math]::Ceiling($m.Count/1000); for($i=0;$i -lt $n;$i++){$o=New-Object System.Collections.ArrayList; for($j=$i;$j -lt $m.Count;$j+=$n){[void]$o.Add($m[$j])}; [IO.File]::WriteAllText($d+'pieces\'+$i+'.txt',($o -join [char]10)+[char]10)}; [IO.File]::WriteAllText($d+'frontier_count',[string]$n+[char]10)"
if errorlevel 1 goto broken
set /p TOTAL=<".git\frontier_count"
set "N=0"
:next_piece
if %N% GEQ %TOTAL% goto all_in
git fetch -q --no-tags --no-write-fetch-head --filter=blob:none --stdin origin < ".git\pieces\%N%.txt"
if errorlevel 1 goto piece_failed
set "TRIES=0"
set /a N+=1
echo Piece %N% of %TOTAL% done.
goto next_piece
:piece_failed
set /a TRIES+=1
if %TRIES% GEQ 40 goto gave_up
echo The internet dropped. Trying this piece again in 15 seconds.
ping -n 16 127.0.0.1 >nul
goto next_piece

:all_in
echo Putting the files in place...
git reset -q --hard %WANT%
if errorlevel 1 (
  echo.
  echo The update didn't finish. Close the game if it's open, and run this again.
  pause
  exit /b 1
)
if not defined FIRST goto packages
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

:packages
cd /d "%GAME%"
echo ready> ".git\frontier_ready"
call :find_python
if not defined PY goto no_python
%PY% -m pip install -q --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
  echo.
  echo Some of what the game needs didn't install. Check the internet, and if it won't start, send Kyle a picture of this window.
  pause
)

:play
cd /d "%GAME%"
call :find_python
if not defined PY goto no_python
echo Starting Frontier...
%PY% main.py
if errorlevel 1 pause
exit /b

:gave_up
if not defined FIRST (
  echo The internet keeps dropping, so you're playing the version you've got. The update carries on next time.
  goto play
)
echo.
echo The internet has been down for a while, so this has stopped. What you've downloaded is kept.
echo Run this again when it's back and it'll carry on from here.
pause
exit /b 1

:broken
echo.
echo Something went wrong getting the list of files. Send Kyle a picture of this window.
pause
exit /b 1

rem ---- a Python that already runs the game, else one that can (the picture library isn't made for the very newest Python)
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
