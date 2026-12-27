@echo off
rem Saves your changes, gets the latest from GitHub, then uploads.
cd /d "%~dp0"

git add -A || goto fail
git diff --cached --quiet
if not errorlevel 1 goto sync

set "msg=Update designs"
set /p "msg=Describe your changes (or press Enter): "
git commit -m "%msg%" || goto fail

:sync
git pull --no-rebase --no-edit || goto fail
git push || goto fail
echo.
echo Done. Everything is synced.
pause
exit /b 0

:fail
echo.
echo Something went wrong. Read the message above.
pause
exit /b 1
