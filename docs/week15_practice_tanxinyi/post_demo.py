import requests

# 目标接口：公开的测试 API，接收 POST 并返回创建的资源
url = "https://jsonplaceholder.typicode.com/posts"

# 这就是"JSON 请求体"：一个 Python 字典，requests 会自动转成 JSON 发送
payload = {
    "title": "week15 practice",
    "body": "learn HTTP POST with JSON body",
    "userId": 1,
}

# json=payload 会把字典序列化成 JSON 放进请求体，并设置 Content-Type: application/json
r = requests.post(url, json=payload)

print("状态码:", r.status_code)
print("响应 JSON:", r.json())
