import requests

url = "http://127.0.0.1:9931/v1/chat/completions"

letter= {
    "messages": [
        {"role": "user", "content": "Say hi to Dave in one short sentence."}
    ]
}

response = requests.post(url, json=letter)
data = response.json()

print(data["choices"][0]["message"]["content"])