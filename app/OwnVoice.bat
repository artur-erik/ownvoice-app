@echo off
rem OwnVoice: double-click to start. The first start sets up Python packages (a few minutes), later starts are quick.
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo First start: setting up OwnVoice ^(needs Python 3.10 or newer and internet, once^)...
  python -m venv .venv || (echo Python was not found. Install it from https://www.python.org/downloads/ and try again. & pause & exit /b 1)
  ".venv\Scripts\python" -m pip install --quiet -r requirements.txt || (echo Installing the packages failed. & pause & exit /b 1)
)
".venv\Scripts\python" -m ownvoice.gui
