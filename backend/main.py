import os
from typing import List
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai

# Load env
load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables!")

genai.configure(api_key=api_key)

# ✅ Use stable model
model = genai.GenerativeModel("gemini-1.5-flash")

app = FastAPI(title="ChatBot API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MODELS

class Message(BaseModel):
    role: str  # 'user' or 'model' (Gemini uses 'model', not 'assistant')
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]

class ChatResponse(BaseModel):
    response: str
    success: bool



# CUSTOM REPLY

def get_custom_reply(text: str):
    text = text.lower()

    # 👋 Greetings
    if "hi" in text or "hello" in text or "hey" in text:
        return "Hello bhai "

    if "good morning" in text:
        return "Good morning  Ready for the day?"

    if "good evening" in text:
        return "Good evening Kaise ho bhai?"

    if "good night" in text:
        return "Good night  Sweet dreams!"

    # 🧠 Basic talk
    if "kaise ho" in text:
        return "Main mast hu bhai  tu bata?"

    if "kya kar rahe ho" in text:
        return "Tere liye ready baitha hu "

    if "free ho" in text:
        return "Haan bhai, always ready "

    if "busy ho" in text:
        return "Tere liye kabhi busy nahi "

    # 🤖 Identity
    if "who are you" in text or "tum kaun ho" in text:
        return "Main Jarvis hoon  tera personal AI assistant"

    if "kisne banaya" in text:
        return "Mujhe ek talented developer ne banaya  (tum hi ho bhai)"

    # 😂 Fun replies
    if "i love you" in text:
        return "Love you too bhai "

    if "tu pagal hai" in text:
        return "Thoda sa  but intelligent bhi"

    if "joke suna" in text:
        return "Programmer ka joke: Why do Java developers wear glasses? Because they can't C "

    if "bore ho raha hu" in text:
        return "Chal kuch interesting karte hain "
    if"number"in text:
        return"6386357016"
    if"email"in text:
        return"shekhmerajudaula@gmai.com"
    

    # ⏰ Time/Date related
    if "time kya hai" in text:
        from datetime import datetime
        return datetime.now().strftime("Time is %H:%M")

    if "date kya hai" in text or "aaj kya hai" in text:
        from datetime import datetime
        return datetime.now().strftime("Today is %d %B %Y")

    # 🌐 Internet related
    if "youtube open" in text:
        return "Opening YouTube "

    if "google open" in text:
        return "Opening Google "

    # 💻 Work related
    if "project" in text:
        return "Project pe focus karo bhai "

    if "coding" in text:
        return "Coding is love  keep going!"

    if "error aa raha hai" in text:
        return "Error nahi bhai, learning opportunity hai "

    # 🧘 Motivation
    if "motivate me" in text:
        return "Tu kar sakta hai bhai  believe in yourself!"

    if "thak gaya hu" in text:
        return "Thoda rest le le bhai phir comeback strong hoga"

    if "give up" in text:
        return "Never give up  success bas thoda door hai"

    # 🍔 Daily life
    if "khana khaya" in text:
        return "Tu bata bhai  kya khaya?"

    if "pani piya" in text:
        return "Pani peete rehna bhai 💧 health important hai"

    if "weather kaisa hai" in text:
        return "Bhai weather mast lag raha hai "

    # 🎯 Random smart replies
    if "kya chal raha hai" in text:
        return "Sab badhiya chal raha hai "

    if "kya kar sakte ho" in text:
        return "Main sab kar sakta hoon bhai  bolo kya chahiye?"

    if "help chahiye" in text:
        return "Bolo bhai, main hoon na "

    if "thank you" in text:
        return "Welcome bhai "

    if "thanks" in text:
        return "Anytime bro "

    if "bye" in text:
        return "Bye bhai  milte hain jaldi"

    return None

# GEMINI RESPONSE

async def get_gemini_response(messages: List[Message]):
    try:
        print("👉 Gemini called")
        
        # Format history for Gemini (Gemini uses 'user' and 'model' roles)
        # We take all messages except the last one as 'history'
        history = [
            {"role": "user" if m.role == "user" else "model", "parts": [m.content]}
            for m in messages[:-1]
        ]
        
        last_message = messages[-1].content

        # Start a chat session
        chat_session = model.start_chat(history=history)
        
        # Generate response asynchronously
        response = await chat_session.send_message_async(last_message)

        # Safety Check: If Gemini blocks the response, .text will raise an error
        if response.candidates and response.candidates[0].content.parts:
            return response.text
        else:
            return "Bhai, AI ne ye message block kar diya (Safety Reason) 🛡️"

    except Exception as e:
        print(f"❌ ERROR: {e}")
        return "AI Error aa gaya bhai 😅"

# ROUTES

@app.get("/")
def home():
    return {"status": "running", "AI": "Gemini Working 🚀"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not request.messages:
        raise HTTPException(status_code=400, detail="Messages required")

    last_message_text = request.messages[-1].content.strip()

    # 1. Check Custom Reply
    custom = get_custom_reply(last_message_text)
    if custom:
        return ChatResponse(response=custom, success=True)

    # 2. Fallback to Gemini
    reply = await get_gemini_response(request.messages)

    return ChatResponse(response=reply, success=True)

@app.get("/health")
def health():
    return {"status": "ok"}

# RUN

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)