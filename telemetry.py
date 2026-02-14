import requests
import json
from datetime import datetime

def fetch_iss_position():
    """Get current ISS position from NASA API"""
    url = "http://api.open-notify.org/iss-now.json"
    response = requests.get(url)
    return response.json()

# Test it:
data = fetch_iss_position()
print(json.dumps(data, indent=2))