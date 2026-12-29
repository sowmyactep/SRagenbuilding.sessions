import os
import sys

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Please add the api_key to .env has there is no API_KEY added")
    sys.exit()

model = ChatGoogleGenerativeAI(
    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
    api_key = api_key,
    timeout = 60,
)

reply=model.invoke("In one sentence, what is kirana shop?")
print(reply.text)