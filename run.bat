@echo off
echo Setting up Fishing Gear Store Environment...

python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo Python is not installed. Please install Python and add it to PATH.
    pause
    goto :EOF
)

IF NOT EXIST "venv" (
    echo Creating virtual environment...
    python.exe -m venv venv
)

call venv\Scripts\activate
echo Installing dependencies...
pip install -r requirements.txt

IF NOT EXIST ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo Please configure your .env file before production use!
)

echo Starting server on http://localhost:8000 ...
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause
