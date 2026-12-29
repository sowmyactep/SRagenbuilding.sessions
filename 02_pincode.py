import requests
pincode = input("Enter the pincode:")
url = f"https://api.zippopotam.us/IN/{pincode}"


response = requests.get(url, timeout=15)

if response.status_code != 200:
    print("NOt found in this api data")
else : 
    data= response.json()
    print(data)
    print(type(data))
    print(data['country'])