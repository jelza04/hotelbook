import requests
import json

BASE_URL = "http://localhost:8000"

def test_register():
    import time
    ts = int(time.time())
    print(f"Testing Registration for user_{ts}...")
    payload = {
        "email": f"test_{ts}@example.com",
        "username": f"user_{ts}",
        "password": "testpassword123",
        "full_name": "Test User",
        "role": "student",
        "department": "CS"
    }
    try:
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

def test_login():
    print("\nTesting Login...")
    payload = {
        "username": "testuser_unique",
        "password": "testpassword123"
    }
    try:
        # FastAPI OAuth2 expects form-data
        response = requests.post(f"{BASE_URL}/api/auth/login", data=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

def test_me(token):
    print("\nTesting /me...")
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(f"{BASE_URL}/api/auth/me", headers=headers)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    import time
    ts = int(time.time())
    username = f"user_{ts}"
    email = f"test_{ts}@example.com"
    
    print(f"Testing Registration for {username}...")
    payload = {
        "email": email,
        "username": username,
        "password": "testpassword123",
        "full_name": "Test User",
        "role": "student",
        "department": "CS"
    }
    
    resp_reg = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
    print(f"Reg Status: {resp_reg.status_code}")
    
    if resp_reg.status_code == 201:
        print(f"Testing Login for {username}...")
        payload_login = {"username": username, "password": "testpassword123"}
        resp_log = requests.post(f"{BASE_URL}/api/auth/login", data=payload_login)
        print(f"Login Status: {resp_log.status_code}")
        
        if resp_log.status_code == 200:
            token = resp_log.json().get("access_token")
            test_me(token)
        else:
            print(f"Login failed: {resp_log.text}")
    else:
        print(f"Registration failed: {resp_reg.text}")
