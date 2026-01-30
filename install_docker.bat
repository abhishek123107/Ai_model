@echo off
echo 🐳 Docker Installation Guide for Windows
echo.

echo 📋 Checking if Docker is already installed...
docker --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✅ Docker is already installed!
    echo 📍 Version:
    docker --version
    echo.
    echo 🚀 You can now deploy using Docker!
    pause
    exit /b 0
)

echo ❌ Docker not found on your system.
echo.

echo 🔧 Please follow these steps to install Docker:
echo.

echo 1️⃣ Download Docker Desktop for Windows:
echo    📍 URL: https://www.docker.com/products/docker-desktop/
echo.
echo 2️⃣ Click "Download for Windows"
echo.
echo 3️⃣ Run the downloaded installer (Docker Desktop Installer.exe)
echo.
echo 4️⃣ Follow the installation wizard:
echo    - Accept the license agreement
echo    - Use WSL 2 instead of Hyper-V (recommended)
echo    - Allow Docker to restart your computer
echo.
echo 5️⃣ After installation and restart:
echo    - Docker Desktop will start automatically
echo    - Wait for it to complete initialization
echo.
echo 6️⃣ Verify installation:
echo    - Open Command Prompt or PowerShell
echo    - Run: docker --version
echo    - Run: docker-compose --version
echo.

echo 📝 System Requirements:
echo    - Windows 10 64-bit: Pro, Enterprise, or Education (Build 16299 or later)
echo    - Windows 11 64-bit: Home, Pro, Enterprise, or Education
echo    - At least 4GB RAM
echo    - BIOS-level hardware virtualization support
echo.

echo 🚀 After Docker is installed, you can deploy with:
echo    docker-compose up -d
echo.

echo 🌐 Opening Docker download page...
start https://www.docker.com/products/docker-desktop/

pause
