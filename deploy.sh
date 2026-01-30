#!/bin/bash

echo "🚀 Document RAG System - Local Deployment Script"
echo

echo "📋 Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python3 found"

echo
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"

echo
echo "🚀 Starting Document RAG System..."
echo "📍 Application will be available at: http://localhost:8501"
echo "📍 Press Ctrl+C to stop the server"
echo

streamlit run app.py --server.port=8501 --server.address=0.0.0.0
