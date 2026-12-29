phone_password = input("Enter phone password")


if phone_password == 'python123':
    pin = int(input("Enter PIN"))
    if pin == 1234: 
        print("Phone Unlocked")
    else : 
        print("pin wrong") 
else:
    print("pass is wrong")       