import requests

url = "https://api.github.com/users/octocat"

response = requests.get(url)

print("Status code:", response.status_code)

data = response.json()

print("Username:", data["login"])
print("Public repos:", data["public_repos"])
print("Followers:", data["followers"])
print("Profile URL:", data["html_url"])