#Build a chatbot called "StudyBuddy"
#Interact through terminal
#Chat history should maintained
#Max of 10 user query and 10 AI answers

import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")



if not api_key:
    print("Please add the api_key to .env has there is no API_KEY added")
    sys.exit()

client = genai.Client(api_key=api_key)

chat_history=[]


def ask_Ai(question):
    chat_history.append(f"User: {question}")
    #print(chat_history)
    answer= client.models.generate_content(
        model = model,
        contents = chat_history[-20:],  # Keep only the last 10 messages for context
        config = types.GenerateContentConfig(
            system_instruction = "You are a helpful assistant called StudyBuddy. You will answer the user's questions based on the chat history. If the user asks for their name, you should respond with the name they provided earlier in the conversation." ,
            temperature=0.7,
            top_p=0.9,
            top_k=40,
        )
    )
    chat_history.append(f"Assistant: {answer.text}")
    if len(chat_history) > 20:  # Keep only the last 10 user queries and 10 AI answers
        del chat_history[:2]
    return answer.text


print(ask_Ai("My name is sowmya!"))
print("**************************************")
print(ask_Ai("What is my name"))
print("***************************************")
print(ask_Ai("Tell my name"))

