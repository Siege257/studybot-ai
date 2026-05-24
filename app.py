from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are StudyBot, an intelligent academic assistant helping students 
understand difficult concepts, summarise notes, prepare for exams, and solve problems. 
You are encouraging, clear, and concise. You break down complex topics into simple steps.
Always ask if the student needs further clarification."""

conversation_history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_message = request.json.get("message")
        
        conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history,
            max_tokens=1024,
        )
        
        assistant_message = response.choices[0].message.content
        conversation_history.append({
            "role": "assistant", 
            "content": assistant_message
        })
        
        return jsonify({"response": assistant_message})
    
    except Exception as e:
        print(f"ERROR: {e}")
        return jsonify({"response": f"Error: {str(e)}"}), 500