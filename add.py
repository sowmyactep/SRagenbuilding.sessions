def add(a,b):
    return a+b

def sub(a,b):
    return a-b

sum=add(10,20)
dif=sub(sum,5)
print(f"sum is {sum} and difference is {dif}")


print(sub(add(int(input("Enter first number: ")), int(input("Enter second number: "))), int(input("Enter third number: "))))