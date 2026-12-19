import os
import requests
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("API_KEY")

resp = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers={"Authorization": f"Bearer {KEY}"},
    json={
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": "用一句话介绍一下你自己"}],
        "temperature": 0,
        "max_tokens": 100,
    },
    timeout=60,
)
print("status:", resp.status_code)
if resp.status_code != 200:
    print(resp.text[:300])
    raise SystemExit(1)

data = resp.json()
print("content:", data["choices"][0]["message"]["content"])
print("usage:", data.get("usage"))