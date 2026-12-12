import requests

resp = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)
print("状态码:", resp.status_code)
print(resp.json())
