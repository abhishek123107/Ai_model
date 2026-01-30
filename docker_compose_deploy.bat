@echo off
echo 🐳 Docker Compose Deployment Script
echo.

echo 📋 Checking Docker installation...
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker not found. Please run install_docker.bat first.
    pause
    exit /b 1
)

echo ✅ Docker found
echo 📍 Version:
docker --version
echo.

echo 📋 Checking Docker Compose...
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose not found. Please install Docker Desktop which includes Docker Compose.
    pause
    exit /b 1
)

echo ✅ Docker Compose found
echo 📍 Version:
docker-compose --version
echo.

echo 🚀 Building and starting with Docker Compose...
docker-compose up -d --build
if errorlevel 1 (
    echo ❌ Failed to start services
    pause
    exit /b 1
)

echo ✅ Services started successfully
echo.

echo 📊 Service status:
docker-compose ps

echo.
echo 🎉 Deployment complete!
echo 📍 Application is available at: http://localhost:8501
echo.
echo 📋 View logs:
echo    docker-compose logs -f
echo.
echo 🛑 To stop the application:
echo    docker-compose down
echo.
echo 🔄 To restart the application:
echo    docker-compose restart
echo.

pause
