import os

import requests


base_url = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
url = f"{base_url}/predict"
payload = {"feature_1": 5.1, "feature_2": 3.5}

response = requests.post(url, json=payload, timeout=30)
print(f"URL: {url}")
print("Status Code:", response.status_code)
print("Response:", response.json())
