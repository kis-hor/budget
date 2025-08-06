#!/bin/bash

# Expense Tracker Setup Script
echo "🏦 Personal Expense Tracker Setup"
echo "================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✅ Python 3 found"

# Check if MySQL is installed
if ! command -v mysql &> /dev/null; then
    echo "⚠️  MySQL not found. Please install MySQL first:"
    echo "   macOS: brew install mysql"
    echo "   Ubuntu: sudo apt install mysql-server"
    echo "   Then run this script again."
    exit 1
fi

echo "✅ MySQL found"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "📥 Installing Python packages..."
pip install -r requirements.txt

echo ""
echo "🔧 Setup completed! Next steps:"
echo ""
echo "1. Configure your MySQL database:"
echo "   - Start MySQL: brew services start mysql (macOS) or sudo systemctl start mysql (Ubuntu)"
echo "   - Update config.py with your MySQL credentials"
echo ""
echo "2. Initialize the database:"
echo "   python init_db.py"
echo ""
echo "3. Run the application:"
echo "   python app.py"
echo ""
echo "4. Open your browser and go to: http://localhost:5000"
echo ""
echo "📚 For detailed instructions, see README.md"
