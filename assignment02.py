
from os import name


full_name = "   rAVI kumar SHETTY  "
phone = "98450 12345"
address = "45, 3rd Cross, Jayanagar, Bengaluru, 560011"

# The name cleaned up: no extra spaces, each word starting with a capital. Save it in a new variable
print(full_name.strip().title())

#Only the first name
print(full_name.strip().title().split()[0])

#How many characters the cleaned name has.
print(len(full_name.strip().title()))


#The phone number without the space
print(phone.replace(" ", ""))

#The phone number hidden, showing only the last 4 digits: "XXXXXX" followed by the last 4 digits
digits = phone.replace(" ", "")
print("X" * len(digits[-4:]) + digits[-4:])


#The address split into a list at each 
print(list(address.split(", ")))

#first three pin
print(address.split(", ")[-1][:3])

#The city (the second-last item of that list)
print(address.split(",")[-2])

#True or False: is "Bengaluru" in the address?
print("Bengaluru" in address)

#This message, using an f-string with the first name and the area:
#Dear Ravi, your order will reach Jayanagar
print(f"Dear {full_name.strip().title().split()[0]}, your order will reach {address.split(', ')[2]}")