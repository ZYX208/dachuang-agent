import os
import json
import time
import requests
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("API_KEY")
URL = "https://api.deepseek.com/chat/completions"

FREE_PROMPT = "请写一条日常分享文案，直接输出文案本身，不要解释。"
PERSONA_PROMPT = (
    "你是大学生兼职的校园买手，平时在社交平台分享好物。"
    "请用口语化的表达写一条日常分享文案，要有具体的生活场景细节，"
    "避免总结句和AI腔，80字以内。直接输出文案本身，不要解释。"
)


def generate(prompt, n=20):
    out = []
    for i in range(n):
        body = {
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.8,
            "max_tokens": 200,
        }
        r = requests.post(
            URL,
            headers={"Authorization": f"Bearer {KEY}"},
            json=body,
            timeout=60,
        )
        r.raise_for_status()
        text = r.json()["choices"][0]["message"]["content"].strip()
        out.append(text)
        time.sleep(0.5)
        print("generated", i + 1, "/", n)
    return out


free = generate(FREE_PROMPT)
persona = generate(PERSONA_PROMPT)

samples = (
    [{"id": "free_%02d" % (i + 1), "group": "free", "text": t}
     for i, t in enumerate(free)]
    + [{"id": "persona_%02d" % (i + 1), "group": "persona", "text": t}
       for i, t in enumerate(persona)]
)

with open("40条对照生成样本.json", "w", encoding="utf-8") as f:
    json.dump(samples, f, ensure_ascii=False, indent=2)

print("done, total", len(samples))