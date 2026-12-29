bbal = input("ENter the current bank balance ")
withdraw = input("Enter the amount to withdraw ")

if withdraw <= bbal:
    print("Withdrawal successfull")
else:
    print("Insufficient Balance")