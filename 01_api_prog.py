import requests

pin = int(input("Enter the PIN"))
url = f"https://api.zippopotam.us/IN/{pin}"

response = requests.get(url, timeout= 15)

print("Status code : " , response.status_code)
print("Header : " , response.headers["Content-Type"])
print("Body : " , response.json)