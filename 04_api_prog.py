import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not api_key:
    sys.exit("No key is set")

url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
headers= {"x-goog-api-key": api_key}

body = {

 "contents": [

 {"parts": [{"text": "How many people and their names in peppa pig family"}]}

 ]

}

response = requests.post(url, headers=headers, json=body, timeout = 60)


data= response.json()
#print(data)
print(data["candidates"][0]["content"]["parts"][0]["text"])
print("\n Token used : " , data["usageMetadata"]["totalTokenCount"])
