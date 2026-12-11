import requests

url = "https://api.github.com/users/this-user-does-not-exist-98765"

response = requests.get(url)

print("Status code:", response.status_code)
print("Message:", response.json()["message"])