import speech_recognition as sr
import pyttsx3
import requests
import os
from datetime import datetime

# =========================
# INIT
# =========================
engine = pyttsx3.init()
engine.setProperty('rate', 170)

API_URL = "http://localhost:8000/chat"

# =========================
# SPEAK
# =========================
def speak(text):
    print(f"🤖 Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

# =========================
# LISTEN
# =========================
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"🧑 You: {text}")
        return text.lower()
    except Exception as e:
        print("❌ Speech Error:", e)
        return ""

# =========================
# LLM CALL (FastAPI)
# =========================
def get_ai_response(text):
    try:
        data = {
            "messages": [
                {"role": "user", "content": text}
            ]
        }

        res = requests.post(API_URL, json=data)
        return res.json()["response"]

    except Exception as e:
        print("❌ API Error:", e)
        return "Server connect nahi ho raha bhai 😅"
    import os

def find_file(filename, search_path="C:\\Users\\Hp"):
    for root, dirs, files in os.walk(search_path):
        for name in files:
            if filename.lower() in name.lower():
                return os.path.join(root, name)

        for name in dirs:
            if filename.lower() in name.lower():
                return os.path.join(root, name)

    return None

# =========================
# COMMANDS
# =========================
def execute_command(text):
    text = text.lower()

    # 🔥 Open Apps FIRST (priority)
    if "open chrome" in text:
        os.system("start chrome")
        return "Chrome open kar diya"

    if "open notepad" in text:
        os.system("notepad")
        return "Notepad open ho gaya"

    if "open vscode" in text:
        os.system("code")
        return "VS Code open kar diya"

    if "open camera" in text:
        os.system("start microsoft.windows.camera:")
        return "Camera open kar diya"

    if "open resume" in text:
        os.startfile(r"C:\Users\Hp\OneDrive\Documents\RESUMES\resume.1.pdf")
        return "Resume open kar diya"

    # 🔍 SMART FILE SEARCH
    if "open" in text:
        filename = text.replace("open", "").strip()

        speak(f"{filename} search kar raha hu...")

        folders = [
            r"C:\Users\Hp\OneDrive\Documents",
            r"C:\Users\Hp\OneDrive\Desktop",
            r"C:\Users\Hp\Downloads"
        ]

        for folder in folders:
            path = find_file(filename, folder)
            if path:
                os.startfile(path)
                return f"{filename} mil gaya, open kar diya 😎"

        return "File nahi mili bhai 😅"

    # 🕒 Time
    if "time" in text:
        return datetime.now().strftime("Time is %H:%M")

    # 📅 Date
    if any(word in text for word in ["date", "today", "aaj"]):
        return datetime.now().strftime("Today is %d %B %Y")

    # 🌐 YouTube
    if "youtube" in text:
        os.system("start https://www.youtube.com")
        return "YouTube open kar diya"

    # 🔍 Google Search
    if "search" in text:
        query = text.replace("search", "").strip()
        os.system(f"start https://www.google.com/search?q={query}")
        return f"{query} search kar diya"

    return None

# =========================
# MAIN LOOP
# =========================
def run_jarvis():
    speak("Jarvis is ready  😎")

    while True:
        text = listen()

        if not text:
            continue

        if "exit" in text or "close" in text:
            speak("Bye bro 👋")
            break

        # 1. Commands
        command = execute_command(text)
        if command:
            speak(command)
            continue

        # 2. AI
        reply = get_ai_response(text)
        speak(reply)

# =========================
# RUN
# =========================
if __name__ == "__main__":
    run_jarvis()