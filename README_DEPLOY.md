# 🚀 Document RAG System - Deployment Guide

## 📋 Overview
A complete Document RAG (Retrieval Augmented Generation) system that processes PDF documents and answers questions based on uploaded content.

## 🐳 Docker Deployment (Recommended)

### Prerequisites
- Docker installed on your system
- Docker Compose (optional but recommended)

### Quick Start with Docker Compose

1. **Clone or copy the project files**
```bash
# Copy all project files to your deployment directory
```

2. **Build and run with Docker Compose**
```bash
docker-compose up -d
```

3. **Access the application**
- Open: `http://localhost:8501`
- System will be ready to use immediately

### Manual Docker Deployment

1. **Build the Docker image**
```bash
docker build -t document-rag-system .
```

2. **Run the container**
```bash
docker run -d \
  --name document-rag-app \
  -p 8501:8501 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/demo_images:/app/demo_images \
  document-rag-system
```

## 🌐 Cloud Deployment Options

### 1. Heroku
```bash
# Install Heroku CLI
heroku create your-app-name
heroku stack:set container
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

### 2. Railway
```bash
# Install Railway CLI
railway login
railway init
railway up
```

### 3. Render
- Connect your GitHub repository
- Select "Web Service"
- Set build command: `docker build -t app .`
- Set start command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

### 4. AWS ECS
```bash
# Build and push to ECR
aws ecr create-repository --repository-name document-rag
docker build -t document-rag .
docker tag document-rag:latest <aws-account-id>.dkr.ecr.<region>.amazonaws.com/document-rag:latest
docker push <aws-account-id>.dkr.ecr.<region>.amazonaws.com/document-rag:latest
```

## 🖥️ Local Deployment

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation Steps

1. **Install dependencies**
```bash
pip install -r requirements.txt
```

2. **Run the application**
```bash
streamlit run app.py
```

3. **Access the application**
- Open: `http://localhost:8501`

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Set custom port
export PORT=8501

# Optional: Set custom host
export HOST=0.0.0.0
```

### File Permissions
Ensure the following directories are writable:
- `data/` - For uploaded PDF files
- `demo_images/` - For generated images

## 📊 Resource Requirements

### Minimum Requirements
- **CPU**: 1 core
- **RAM**: 512MB
- **Storage**: 1GB
- **Network**: Basic internet connectivity

### Recommended Requirements
- **CPU**: 2 cores
- **RAM**: 1GB
- **Storage**: 5GB
- **Network**: Stable connection

## 🔍 Health Check

### Docker Health Check
```bash
docker ps | grep document-rag-app
```

### Application Health Check
- Access: `http://localhost:8501`
- Should show the Document RAG System interface

## 🚨 Troubleshooting

### Common Issues

1. **Port Already in Use**
```bash
# Kill existing process
lsof -ti:8501 | xargs kill -9
# Or use different port
docker run -p 8502:8501 document-rag-system
```

2. **Permission Issues**
```bash
# Fix directory permissions
chmod 755 data demo_images
```

3. **Memory Issues**
```bash
# Increase Docker memory limit
docker run --memory=2g document-rag-system
```

### Logs and Debugging

1. **Docker Logs**
```bash
docker logs document-rag-app
```

2. **Streamlit Logs**
```bash
# Check application logs in container
docker exec document-rag-app tail -f /dev/stdout
```

## 🔄 Updates and Maintenance

### Updating the Application
```bash
# Pull latest changes
git pull

# Rebuild and restart
docker-compose down
docker-compose up -d --build
```

### Backup Data
```bash
# Backup uploaded files
cp -r data/ backup/data/
cp -r demo_images/ backup/demo_images/
```

## 📈 Scaling

### Horizontal Scaling
```yaml
# docker-compose.yml
services:
  document-rag:
    build: .
    deploy:
      replicas: 3
    ports:
      - "8501-8503:8501"
```

### Load Balancing
Use nginx or cloud load balancer to distribute traffic across multiple instances.

## 🔒 Security

### Basic Security
- Change default port if needed
- Use HTTPS in production
- Implement authentication if required

### Docker Security
```bash
# Run as non-root user
docker run --user 1000:1000 document-rag-system
```

## 📞 Support

### Documentation
- Check `README.md` for usage instructions
- Review `README_LOCAL_LLM.md` for local LLM setup

### Common Questions
- **Q: Can I use my own PDF files?**
  A: Yes! Upload any PDF through the interface.
  
- **Q: Does it work offline?**
  A: Yes, the system works completely offline after deployment.
  
- **Q: What file formats are supported?**
  A: Currently only PDF files are supported.

---

**🎉 Your Document RAG System is now ready for deployment!**
