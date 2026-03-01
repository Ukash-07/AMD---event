@echo off
echo 🎓 Setting up VidyaAI...
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install from https://www.python.org
    pause
    exit /b 1
)

echo ✅ Python found!
echo 📦 Creating virtual environment...
python -m venv venv
call venv\Scripts\activate

echo 📥 Installing dependencies...
pip install -r requirements.txt

echo.
echo ✅ Setup complete!
echo.
echo 👉 To run the app:
echo    1. Set your API key:   set ANTHROPIC_API_KEY=your-key-here
echo    2. Activate env:       venv\Scripts\activate
echo    3. Start server:       python app.py
echo    4. Open browser:       http://localhost:5000
echo.
pause
