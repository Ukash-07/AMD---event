#!/bin/bash
# VidyaAI - One-click setup script (Mac/Linux)
echo "🎓 Setting up VidyaAI..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install from https://www.python.org"
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "👉 To run the app:"
echo "   1. Set your API key:  export ANTHROPIC_API_KEY='your-key-here'"
echo "   2. Activate env:      source venv/bin/activate"
echo "   3. Start server:      python app.py"
echo "   4. Open browser:      http://localhost:5000"
