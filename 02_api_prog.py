import requests
#from dotenv import load_dotenv

#load_dotenv()

url = "https://generativelanguage.googleapis.com/v1beta/models"

no_key = requests.get(url, timeout=15)

print("HTTP", no_key.status_code)
print("Message", no_key.json())


fake_key = requests.get(url, headers= {"x-goog-api-key": "$GEMINI_API_KEY"}, timeout=15)

print("HTTP", fake_key.status_code)
print("Message:" , fake_key.json()["error"])