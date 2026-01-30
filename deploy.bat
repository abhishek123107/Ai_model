@echo off
echo 🚀 Document RAG System - Local Deployment Script
echo.

echo 📋 Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo ✅ Python found

echo.
echo 📦 Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed

echo.
echo 🚀 Starting Document RAG System...
echo 📍 Application will be available at: http://localhost:8501
echo 📍 Press Ctrl+C to stop the server
echo.

streamlit run app.py --server.port=8501 --server.address=0.0.0.0

pause
