@echo off
setlocal
set "DIR=%~dp0"

where python >nul 2>&1
if errorlevel 1 (
  echo error: python not found on PATH. Install Python 3 and retry. 1>&2
  exit /b 1
)

python -m pip install --quiet --disable-pip-version-check Pillow >nul 2>&1

python "%DIR%bomb.py" %*
endlocal
