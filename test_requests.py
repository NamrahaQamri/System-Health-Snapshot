import requests

response = requests.get("https://example.com", timeout=5)

print("Status code:", response.status_code)
print("Response time:", response.elapsed.total_seconds(), "seconds")