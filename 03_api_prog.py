#read and write from .env file
import os
#
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
print(api_key)



if not api_key:
    sys.exit("No key is set")

url = "https://generativelanguage.googleapis.com/v1beta/models"
response = requests.get(url, headers= {"x-goog-api-key": api_key}, timeout=15)

print(response)


if response.status_code!= 200 :
    sys.exit(f"HTTP {response.status_code}: {response.json()["Error"]["message"]}")

print("Your KEY worked")
print(response.json()["models"])

for model in response.json()["models"]:
    if "flash" in model["name"]:
        print("", model["name"].removeprefix("models/"))

