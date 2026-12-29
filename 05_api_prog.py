
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

for m in client.models.list():
    print(m.name)

chat_history=[]

def api_resp_func(questions):
    
    chat_history.append(f"User: {questions}")
    response = client.models.generate_content(

    model="gemini-3.1-flash-lite",

    contents=chat_history,
    )
    
    chat_history.append(f"models: {response.text}")
    return response.text

   
print(chat_history)
print("***************************")
print(api_resp_func("My name is sowmya"))
print("***************************")
print(api_resp_func("What is my name"))
print("***************************")
print(api_resp_func("Sowmya's daughter ditya is elder who born in 2023 in ireland"))
print("***************************")
print(api_resp_func("Sowmya's son Reyansh is one year old"))
print("***************************")
print(api_resp_func("What is sowmya kids name"))
print("***************************")
print(api_resp_func("Which kid is elder"))
print("***************************")
print(chat_history)
