#!/bin/bash

# Simple run script for Expense Tracker
echo "🏦 Starting Personal Expense Tracker..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if database is initialized
if ! python -c "from app import db; db.engine.execute('SELECT 1')" 2>/dev/null; then
    echo "⚠️  Database not initialized. Running database setup..."
    python init_db.py
fi

# Start the application
echo "🚀 Starting Flask application..."
echo "📱 Access the app at: http://localhost:5000"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

python app.py
