@echo off
echo 🐳 Docker Deployment Script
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

echo 📦 Building Docker image...
docker build -t document-rag-system .
if errorlevel 1 (
    echo ❌ Failed to build Docker image
    pause
    exit /b 1
)

echo ✅ Docker image built successfully

echo.
echo 🚀 Starting container...
docker run -d --name document-rag-app -p 8501:8501 document-rag-system
if errorlevel 1 (
    echo ❌ Failed to start container
    pause
    exit /b 1
)

echo ✅ Container started successfully
echo.

echo 📊 Container status:
docker ps | findstr document-rag-app

echo.
echo 🎉 Deployment complete!
echo 📍 Application is available at: http://localhost:8501
echo.
echo 🛑 To stop the application:
echo    docker stop document-rag-app
echo.
echo 🗑️  To remove the container:
echo    docker rm document-rag-app
echo.

pause
