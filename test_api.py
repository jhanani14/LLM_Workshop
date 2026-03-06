import requests
import json


url = 'http://127.0.0.1:5000/api/compare'

data = {
    'priority': 'price',
    'product_a': 'iPhone 15: Premium smartphone, latest A17 Pro chip, $999',
    'product_b': 'Samsung Galaxy S24: Android smartphone, Snapdragon 8 Gen 3, $899'
}

print("Sending request to Flask API...")
print(json.dumps(data, indent=2))

try:
    response = requests.post(url, json=data, timeout=30)
    print(f"\nStatus: {response.status_code}")
    result = response.json()
    print(json.dumps(result, indent=2))
except Exception as e:
    print(f"Error: {e}")
