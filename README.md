# 🎓 VidyaAI — AI-Powered Learning Platform
### *AMD Slingshot 2025 | Theme: AI in Education & Skilling*

---

## 🌟 What This App Does

VidyaAI is an intelligent learning platform that helps students understand **any topic** through:

- 📖 **Smart Explanations** — Real-life analogies + clear breakdowns, any difficulty level
- 🧠 **AI Quizzes** — Auto-generated MCQs with explanations for wrong answers
- 💬 **Chat Tutor** — Ask follow-up questions, get instant answers
- 🗺️ **Learning Roadmaps** — Step-by-step path to master any subject
- 🌐 **8 Indian Languages** — Tamil, Hindi, Telugu, Kannada, Malayalam, Bengali, Marathi + English

---

## 🛠️ Setup Instructions (Step-by-Step)

### Step 1 — Install Python
- Download Python 3.10 or above from: https://www.python.org/downloads/
- During installation on Windows, **check "Add Python to PATH"**
- Verify: open Terminal/Command Prompt and type: `python --version`

### Step 2 — Get Your Anthropic API Key
1. Go to: https://console.anthropic.com
2. Sign up / Log in
3. Click **"API Keys"** → **"Create Key"**
4. Copy the key (starts with `sk-ant-...`)

### Step 3 — Open Terminal in the Project Folder
- **Windows**: Right-click inside the `ai-learning-app` folder → "Open in Terminal"
- **Mac**: Right-click the folder → "New Terminal at Folder"

### Step 4 — Install Dependencies

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 5 — Set Your API Key

**Mac / Linux:**
```bash
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

**Windows (Command Prompt):**
```cmd
set ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

### Step 6 — Run the App
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### Step 7 — Open in Browser
Go to: **http://localhost:5000**

---

## 🚀 Features Walkthrough

### 📖 Learn Tab
1. Type any topic (e.g. "Recursion", "Photosynthesis", "World War 2")
2. Select your level (Beginner / Intermediate / Advanced)
3. Select your language
4. Click **Explain**

You'll get:
- A relatable analogy to start with
- Clear structured explanation with examples
- A key trick to remember
- Related topics to explore

### 🧠 Quiz Tab
- Enter a topic and click "Generate Quiz"
- Answer 5 MCQs
- Get instant feedback + explanation for every answer
- Score tracker

### 💬 Ask AI Tab
- Ask any follow-up question about the topic
- AI remembers the conversation context
- Works in all 8 languages

### 🗺️ Roadmap Tab
- Enter any skill/subject
- Get a personalized 5-6 step learning path
- Each step shows time estimate and what to learn

---

## 🎯 Quick Topic Ideas to Demo

| Topic | Why it's great to demo |
|-------|------------------------|
| Recursion | Shows code + analogy |
| Machine Learning | Shows AI explaining AI! |
| Photosynthesis | Shows science explanation |
| French Revolution | Shows history |
| Calculus Derivatives | Shows math with examples |
| DNA and Genetics | Shows biology |

---

## 📁 Project Structure

```
ai-learning-app/
├── app.py                    # Flask backend (all API endpoints)
├── requirements.txt          # Python dependencies
├── setup.sh                  # Mac/Linux setup script
├── setup.bat                 # Windows setup script
├── README.md                 # This file
└── frontend/
    └── build/
        └── index.html        # Complete frontend (single file)
```

---

## 🏆 Why This Will Win AMD Slingshot

1. **Real Problem**: Millions of Indian students struggle with complex topics due to language barriers
2. **AI-Powered**: Uses Claude AI for explanations, quizzes, and chat
3. **Multilingual**: Genuinely supports 8 Indian languages in native script
4. **Complete Product**: Not just a demo — 4 full features, all working
5. **Social Impact**: Addresses education equity for Tier 2/3 cities

---

## ⚠️ Troubleshooting

**"ModuleNotFoundError"** → Run `pip install -r requirements.txt` again with venv activated

**"API key not found"** → Make sure you set `ANTHROPIC_API_KEY` before running `python app.py`

**Port already in use** → Change `port=5000` to `port=5001` at the bottom of `app.py`

**Blank page** → Check that `frontend/build/index.html` exists

---

*Built with ❤️ for AMD Slingshot 2025*
