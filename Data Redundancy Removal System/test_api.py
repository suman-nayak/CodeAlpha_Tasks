import urllib.request
import urllib.error
import json
import random

url = "http://127.0.0.1:5000/api/submit-data"
headers = {'Content-Type': 'application/json'}

# Generate a random product ID every time we run the script (e.g., PROD-4892)
random_product_id = f"PROD-{random.randint(1000, 9999)}"

def send_request(test_name, payload):
    print(f"\n--- {test_name} ---")
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers)
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(f"Status: {response.status}")
            print(f"Response: {json.dumps(result, indent=2)}")
    except urllib.error.HTTPError as e:
        result = json.loads(e.read().decode())
        print(f"Status: {e.code}")
        print(f"Response: {json.dumps(result, indent=2)}")

# ---------------------------------------------------------
# TEST 1: Send brand new, unique data
# ---------------------------------------------------------
payload_1 = {
    "user_email": "hello@example.com",
    "product_id": random_product_id,  # Uses the random ID
    "rating": 5,
    "review_text": "First time testing this!"
}
send_request("TEST 1: Sending Unique Data", payload_1)

# ---------------------------------------------------------
# TEST 2: Send the exact same data again (Redundancy Test)
# ---------------------------------------------------------
send_request("TEST 2: Sending Redundant Data (Should be blocked)", payload_1)

# ---------------------------------------------------------
# TEST 3: Send different data (False Positive Test)
# ---------------------------------------------------------
payload_2 = {
    "user_email": "another_user@example.com", 
    "product_id": random_product_id,  # Uses the exact same random ID for the second user
    "rating": 5,
    "review_text": "First time testing this!"
}
send_request("TEST 3: Sending False Positive (Different user, same text)", payload_2)