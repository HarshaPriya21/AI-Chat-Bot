import os
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import google.generativeai as genai
from model import ChatBot

#config .env
load_dotenv()

#apikey
API_KEY=os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("Gemini key is empty")

#app
app=FastAPI()
#configure  api to gemini
genai.configure(api_key=API_KEY)
model=genai.GenerativeModel("gemini-flash-latest")

#middle ware
app.addmiddleware(CORSMiddleware,
                  allow_methods=["*"],allow_headers=["*"],allow_origins=["*"]
                  )
@app.post("/chat")
async def ChatBotFN(req:ChatBot):
    chat_session = model.start_chat(history=[])
    try:
        response = chat_session.send_message(req.message)
        if not response:
            ValueError("Empty response")
        return {"reply":response.text}