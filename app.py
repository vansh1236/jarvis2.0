from flask import Flask, render_template, jsonify
import speech_recognition as sr
from openai import OpenAI
import os
import threading

app = Flask(__name__)

# 🔑 API (OpenRouter)
client = OpenAI(
    api_key="YOUR_API_KEY_HERE",
    base_url="https://openrouter.ai/api/v1"
)

# 🔊 NATURAL VOICE (Mac)
def speak(text):
    try:
        os.system(f'say -v Samantha "{text}"')
    except Exception as e:
        print("❌ TTS Error:", e)

# 🎤 LISTEN
def listen():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5, phrase_time_limit=6)

        command = r.recognize_google(audio, language="en-IN")
        print("👤 You said:", command)
        return command.lower()

    except Exception as e:
        print("❌ Listen Error:", e)
        return ""

# 🤖 AI
def ask_ai(query):
    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-3-8b-instruct",
            messages=[
                {"role": "system", "content": "You are Jarvis, a smart and short AI assistant."},
                {"role": "user", "content": query}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        print("❌ AI Error:", e)
        return "Bhai AI me problem aa rahi hai"

# 🌐 ROUTES
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/voice")
def voice():
    try:
        command = listen()

        if command == "":
            return jsonify({"user": "", "jarvis": "Kuch samajh nahi aaya"})

        reply = ask_ai(command)

        # ✅ UI ko turant bhej do
        response = {"user": command, "jarvis": reply}

        # 🔥 Background me voice (UI delay nahi hoga)
        threading.Thread(target=speak, args=(reply,)).start()

        return jsonify(response)

    except Exception as e:
        print("❌ Route Error:", e)
        return jsonify({"user": "", "jarvis": "Error aa gaya bhai"})

# 🚀 RUN
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)