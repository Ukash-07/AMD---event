from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
import json
import os

app = Flask(__name__, static_folder='frontend/build', static_url_path='')
CORS(app)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Best free Groq model - fast and very smart
GROQ_MODEL = "llama-3.3-70b-versatile"

LANGUAGE_MAP = {
    "english": "English",
    "tamil": "Tamil (தமிழ்)",
    "hindi": "Hindi (हिन्दी)",
    "telugu": "Telugu (తెలుగు)",
    "kannada": "Kannada (ಕನ್ನಡ)",
    "malayalam": "Malayalam (മലയാളം)",
    "bengali": "Bengali (বাংলা)",
    "marathi": "Marathi (मराठी)"
}

def ask_groq(messages, system=None, max_tokens=2000):
    """Helper to call Groq API"""
    msgs = []
    if system:
        msgs.append({"role": "system", "content": system})
    msgs.extend(messages)
    
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=msgs,
        max_tokens=max_tokens,
        temperature=0.7
    )
    return response.choices[0].message.content

def clean_json(text):
    """Remove markdown code fences from JSON response"""
    text = text.strip()
    if text.startswith("```"):
        parts = text.split("```")
        text = parts[1] if len(parts) > 1 else text
        if text.startswith("json"):
            text = text[4:]
    text = text.strip().rstrip("```").strip()
    return text


@app.route('/api/explain', methods=['POST'])
def explain_topic():
    data = request.json
    topic = data.get('topic', '')
    level = data.get('level', 'beginner')
    language = data.get('language', 'english')
    
    lang_name = LANGUAGE_MAP.get(language, "English")
    
    system = "You are an enthusiastic, friendly AI tutor. Always respond with valid JSON only. No extra text outside the JSON."
    
    prompt = f"""Explain the topic: "{topic}"

Level: {level}
Language: {lang_name}

Instructions:
- Explain entirely in {lang_name}. If not English, use the native script.
- Start with a super relatable real-life analogy or story (2-3 sentences) that makes the concept click instantly
- Give a clear, structured explanation broken into 3-4 short sections with emoji headers
- Include 1-2 simple worked examples with step-by-step breakdown
- Add a memorable key trick at the end
- Use simple words for beginner, more technical for intermediate/advanced
- Make it feel like a smart friend is teaching, not a textbook
- Keep total length reasonable: ~300-400 words

Respond with ONLY this JSON (no other text):
{{
  "analogy": "opening analogy/story here",
  "explanation": "full explanation in markdown with emoji headers",
  "key_trick": "one memorable tip or fact",
  "difficulty_rating": "Easy",
  "related_topics": ["topic1", "topic2", "topic3"]
}}"""

    try:
        response_text = ask_groq([{"role": "user", "content": prompt}], system=system)
        response_text = clean_json(response_text)
        result = json.loads(response_text)
    except json.JSONDecodeError:
        result = {
            "explanation": response_text if 'response_text' in locals() else "Error generating explanation.",
            "analogy": "",
            "key_trick": "",
            "difficulty_rating": "Medium",
            "related_topics": []
        }
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    return jsonify(result)


@app.route('/api/quiz', methods=['POST'])
def generate_quiz():
    data = request.json
    topic = data.get('topic', '')
    level = data.get('level', 'beginner')
    language = data.get('language', 'english')
    
    lang_name = LANGUAGE_MAP.get(language, "English")
    
    system = "You are a quiz generator. Always respond with valid JSON only. No extra text, no markdown, just the JSON array."

    prompt = f"""Generate 5 multiple choice quiz questions about "{topic}" for {level} level.
Language: {lang_name} - write questions and options in {lang_name}.

Respond with ONLY a JSON array (no other text):
[
  {{
    "question": "question text here",
    "options": ["A) option1", "B) option2", "C) option3", "D) option4"],
    "correct": "A",
    "explanation": "why this answer is correct - make it educational and fun"
  }}
]

Rules:
- Questions should test real understanding, not just memorization
- Make wrong options believable (common misconceptions)
- Explanations should teach something new
- Vary difficulty: 2 easy, 2 medium, 1 tricky
- correct field must be exactly "A", "B", "C", or "D" only"""

    try:
        response_text = ask_groq([{"role": "user", "content": prompt}], system=system)
        response_text = clean_json(response_text)
        questions = json.loads(response_text)
        if not isinstance(questions, list):
            questions = []
    except Exception as e:
        questions = []
    
    return jsonify({"questions": questions})


@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    message_text = data.get('message', '')
    topic = data.get('topic', '')
    history = data.get('history', [])
    language = data.get('language', 'english')
    
    lang_name = LANGUAGE_MAP.get(language, "English")
    
    system = f"""You are a friendly, encouraging AI tutor helping a student learn about "{topic}".
Respond in {lang_name}. Keep answers concise (2-4 sentences unless more detail is needed).
Be warm, use analogies, and celebrate when students understand something.
If they are confused, try a different explanation approach."""

    messages = history[-10:] + [{"role": "user", "content": message_text}]
    
    try:
        reply = ask_groq(messages, system=system, max_tokens=500)
        return jsonify({"response": reply})
    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"}), 500


@app.route('/api/roadmap', methods=['POST'])
def get_roadmap():
    data = request.json
    topic = data.get('topic', '')
    level = data.get('level', 'beginner')
    
    system = "You are a learning path designer. Always respond with valid JSON only. No extra text outside the JSON."

    prompt = f"""Create a learning roadmap for "{topic}" starting from {level} level.

Respond with ONLY this JSON (no other text):
{{
  "steps": [
    {{"step": 1, "title": "title here", "description": "what to learn", "duration": "1-2 days", "resources": ["resource1"]}},
    {{"step": 2, "title": "title here", "description": "what to learn", "duration": "2-3 days", "resources": ["resource1"]}},
    {{"step": 3, "title": "title here", "description": "what to learn", "duration": "3-4 days", "resources": ["resource1"]}},
    {{"step": 4, "title": "title here", "description": "what to learn", "duration": "1 week", "resources": ["resource1"]}},
    {{"step": 5, "title": "title here", "description": "what to learn", "duration": "1 week", "resources": ["resource1"]}}
  ],
  "total_time": "estimated total time",
  "prerequisites": ["prereq1", "prereq2"]
}}
Make it practical and achievable for a student."""

    try:
        response_text = ask_groq([{"role": "user", "content": prompt}], system=system, max_tokens=1500)
        response_text = clean_json(response_text)
        result = json.loads(response_text)
    except Exception as e:
        result = {"steps": [], "total_time": "N/A", "prerequisites": []}
    
    return jsonify(result)


@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if path and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')


if __name__ == '__main__':
    print("🎓 VidyaAI is starting...")
    print("✅ Using Groq AI (Free)")
    print("🌐 Open http://localhost:5000 in your browser")
    print("")
    app.run(debug=True, port=5000)
