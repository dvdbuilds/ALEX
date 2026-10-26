import requests
from tools.maths import CALCULATE_TOOL

url = "http://127.0.0.1:8080/v1/chat/completions"

letter = {
    "messages": [
        {"role": "user", "content": "What's 4821 times 2309?"}
    ],
    "tools": [CALCULATE_TOOL],
}

response = requests.post(url, json=letter)
data = response.json()

print(data["choices"][0]["message"])