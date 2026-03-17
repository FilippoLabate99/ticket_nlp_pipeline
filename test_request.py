# Uno script veloce per testare l'API

import requests

url = "http://127.0.0.1:8000/api/v1/analyze-ticket"
payload = {
    "ticket_id": "TCK-99832",
    "text": "I am furious! My order #12345 from Amazon arrived completely broken yesterday. I want a refund immediately or I will call my lawyer John Doe."
}

response = requests.post(url, json=payload)
print(response.json())