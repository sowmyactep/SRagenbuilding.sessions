import os
import sys
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain.agents import create_agent  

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

@tool
def add_number(num1: float, num2: float) -> float:
    """Add two numbers and return the total"""
    print(f" [tool] add_numbers ran with num1={num1}, num2={num2}")
    return num1 + num2

@tool
def sub_number(num3: float, num4: float) -> float:
    """Subtract two numbers and return the total"""
    print(f" [tool] sub_numbers ran with num3={num3}, num4={num4}")
    return num3 - num4

agent = create_agent(
    model=model,
    tools=[add_number, sub_number],
    system_prompt="You are a helpful assistant that can perform addition and subtraction using the provided tools. Use the tools when necessary to answer user queries."
)

question= """ I paid 250 ruppes for vegetables and 175 rupees for milk. How much money did I spend in total? Then I gave 500 rupees to the shopkeeper. How much money spent?"""
print("You:", question)
result = agent.invoke({"messages": [{"role": "user", "content": question}]})

print("\n--- what happened , step by step --- ")
for message in result["messages"]:
    if message.type == "human":
        print("User asked: ", message.text)
    elif message.type == "ai" and message.tool_calls:
        for call in message.tool_calls:
            print(f"Gemini asked:", call["name"], call["args"])
    elif message.type == "tool":
        print("Tool answered : ", message.text)
    elif message.type == "ai":
        print("Gemini answered: ", message.text)