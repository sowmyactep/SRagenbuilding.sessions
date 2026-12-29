def sum_of_two(a: int | float, b: int | float) -> int | float:
    """Return the sum of two numbers."""
    return a + b


def main() -> None:
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))
    print(f"The sum of {first} and {second} is {sum_of_two(first, second)}")
