from langchain.tools import tool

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

add_result = add_number.invoke({"num1": 5, "num2": 10})
sub_result = sub_number.invoke({"num3": add_result, "num4": 5})
print(f"Addition Result: {add_result}")
print(f"Subtraction Result: {sub_result}")
