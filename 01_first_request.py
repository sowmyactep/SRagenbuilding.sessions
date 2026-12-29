import requests
url = "https://api.zippopotam.us/IN/560011"


response = requests.get(url, timeout=15)
print("status code :" , response.status_code, end="\n\n")
print("response body :" , response.json(), end="\n\n")
print("response headers :" , response.headers, end="\n\n")
print("content type :" , response.headers['Content-Type'], end="\n\n")
