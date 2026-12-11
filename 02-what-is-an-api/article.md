# What Is an API? A Beginner's Guide with a Python Example

Every time you check the weather on your phone, your app asks a server for data. The server sends the data back, and the app displays it. An API makes this conversation possible.

In this tutorial, you will learn what an API is using a simple restaurant analogy. Then you will call a real API with Python and read the response. It takes about 20 minutes, and you do not need any prior experience with APIs.

## What You Will Learn

By the end of this tutorial, you will know how to:

- Explain what an API is in plain language.
- Describe the parts of an API call: request, response, endpoint, and status code.
- Read JSON, the format APIs use to send data.
- Call a real API with Python.
- Read an error response, such as 404

## What Is an API?

API stands for **Application Programming Interface**. It is a set of rules that lets one program ask another program for data or for an action.

You use APIs every day without noticing them. A weather app uses one to get today's forecast. A shopping site uses one to process your payment. The "Log in with Google" button uses one to confirm who you are.

## The Restaurant Analogy

Imagine you are sitting in a restaurant. You do not walk into the kitchen to cook your own food. Instead, you tell the waiter what you want. The waiter carries your order to the kitchen. The kitchen prepares the food, and the waiter brings it back to your table.

An API works the same way:

- **You** are the client (your app or program).
- **The waiter** is the API. It carries your request and brings back the reply.
- **The kitchen** is the server. It holds the data and does the work.

![Diagram of the restaurant analogy: client, API, and server](images/05-restaurant-analogy.png)

The waiter also sets the rules. You can only order what is on the menu. An API works the same way: you can only ask for what it allows.

## Key Terms

These terms appear throughout this tutorial:

| Term | Meaning |
|------|---------|
| **Client** | The program that asks for data, such as your Python script |
| **Server** | The computer that stores the data and sends it back |
| **Request** | The message the client sends to ask for something |
| **Response** | The message the server sends back |
| **Endpoint** | The web address (URL) you send a request to |
| **JSON** | A text format for sending data, made of names and values |
| **Status code** | A number that tells you whether the request worked |

## Prerequisites

Before you start, make sure you have:

- Python installed on your computer.
- A terminal, such as the one inside VS Code
- A virtual environment with the `requests` library installed

If you have never made a virtual environment, follow my earlier tutorial first: [How to Create and Use a Python Virtual Environment on Windows](https://srushtikothiya.hashnode.dev/how-to-create-and-use-a-python-virtual-environment-windows). Then, with the environment active, run:

```powershell
pip install requests
```

This tutorial uses GitHub's public API. You don't need an account, password, or API key.

## Step 1: See an API Response in Your Browser

You can talk to an API without writing any code. Your browser can send a request for you.

Open a new browser tab and go to this address:

```
https://api.github.com/users/octocat
```

This address is the **endpoint**. It asks GitHub for public information about a user named `octocat`, a demo account GitHub uses in its own examples.

Your browser shows text that looks like this:

```json
{
  "login": "octocat",
  "id": 583231,
  "name": "The Octocat",
  "company": "@github",
  "location": "San Francisco",
  "public_repos": 8,
  "followers": 25556
}
```

This is only a short piece of the full response. The real response is longer.

This text is **JSON**. Each line has a name on the left and a value on the right. For example, `"public_repos": 8` means this user has 8 public repositories. Your numbers may be different, because they change when users gain followers or create repositories.

![Browser showing the JSON response from the GitHub API](images/01-api-in-browser.png)

You just made a request and received a response. That is all an API call is.

## Step 2: Call the API with Python

Now you will do the same thing with code.

1. Create a new file named `get_profile.py`.
2. Paste this code and save the file:

```python
import requests

url = "https://api.github.com/users/octocat"

response = requests.get(url)

print("Status code:", response.status_code)

data = response.json()

print("Username:", data["login"])
print("Public repos:", data["public_repos"])
print("Followers:", data["followers"])
print("Profile URL:", data["html_url"])
```

![The get_profile.py code in VS Code](images/02-python-code.png)

### How the code works

Here is what each part does:

- `import requests` loads the library that sends web requests.
- `url = "..."` stores the endpoint in a variable.
- `requests.get(url)` sends a **GET request**. A GET request asks the server to send data back. The reply is stored in `response`.
- `response.status_code` is the number that tells you if the request worked.
- `response.json()` converts the JSON text into a Python dictionary, so you can read it easily.
- `data["login"]` reads one value from the dictionary. The text inside the brackets is the name from the JSON.

### Run the script

In your terminal, run:

```powershell
python get_profile.py
```

You should see output like this:

```
Status code: 200
Username: octocat
Public repos: 8
Followers: 25556
Profile URL: https://github.com/octocat
```

Status code `200` means the request worked. The other lines match the JSON you saw in your browser. Your follower count may be different.

![Terminal output of get_profile.py](images/03-python-output.png)

## Step 3: See What Happens When Something Goes Wrong

Real programs must handle errors. Here you will ask the API for a user that does not exist.

1. Create a new file named `check_error.py`.
2. Paste this code and save the file:

```python
import requests

url = "https://api.github.com/users/this-user-does-not-exist-98765"

response = requests.get(url)

print("Status code:", response.status_code)
print("Message:", response.json()["message"])
```

3. Run it:

```powershell
python check_error.py
```

You should see:

```
Status code: 404
Message: Not Found
```

The server understood your request, but it could not find that user. The status code `404` tells you what went wrong, and the message explains it in words.

![Terminal showing a 404 Not Found response](images/04-404-error.png)

Checking the status code before you use the data is a good habit. A `200` means you can trust the data. Any other number means something went wrong.

## Common Status Codes

Status codes are grouped by their first digit. You will see these most often:

| Code | Name | What it means |
|------|------|---------------|
| 200 | OK | The request worked |
| 201 | Created | The request worked, and something new was created |
| 400 | Bad Request | The request was wrong or incomplete |
| 401 | Unauthorized | You need to log in or provide a key |
| 403 | Forbidden | You are not allowed to do this, or you sent too many requests |
| 404 | Not Found | The thing you asked for does not exist |
| 500 | Internal Server Error | The server had a problem |

A simple rule: codes starting with 2 mean success, 4 mean your request had a problem, and 5 mean the server had a problem.

## Troubleshooting

### Error: "ModuleNotFoundError: No module named 'requests'"

**What it means:** Python cannot find the `requests` library.

**Fix:** Activate your virtual environment, then install the library:

```powershell
venv\Scripts\activate
pip install requests
```

### Status code 403 instead of 200

**What it means:** GitHub limits how many requests you can send each hour without logging in. You may have reached the limit.

**Fix:** Wait for an hour, then run the script again.

### Error: "KeyError"

**What it means:** Your code asked for a name that is not in the JSON.

**Fix:** Check the spelling of each name inside the brackets, such as `"login"` and `"public_repos"`. The names must match exactly.

## Summary

You learned how to:

1. Explain an API using the restaurant analogy.
2. Recognize the key terms: client, server, request, response, endpoint, JSON, and status code.
3. Send a request from your browser and read the JSON response.
4. Call an API with Python using `requests.get()`
5. Read the status code to see whether a request worked.

APIs are everywhere, and you now know how a basic API call works.

## Next Steps

Try changing the username in `get_profile.py` to another public GitHub user, and compare the results. Then look at the full JSON response in your browser and pick two more values to print, such as `"location"` or `"created_at"`.