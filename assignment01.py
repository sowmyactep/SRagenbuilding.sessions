#Assignment 1: Electricity bill calculator
#Your electricity company wants a small program that prints a customer's bill. 

#Ask for the customer's name with input()
customer_name= input("Enter the customer name: ")

#Ask for the units used with input() , and convert it with float
units = float(input("Enter the units consumed: "))
rate = 6.5
fixed_charge = 120

energy   = units * rate
subtotal = energy + fixed_charge
tax      = subtotal * 0.09
total = subtotal + tax

print("-" * 30)
print("Electricity Bill")
print("-" * 30)
print(f"Customer name : {customer_name.title().strip()}")
print(f"Units : {units}")
print(f"Energy : {energy}")
print(f"Fixed : {fixed_charge}")
print(f"Tax : {tax}")
print(f"Total : {total}")
print("Rounded", round(total))


