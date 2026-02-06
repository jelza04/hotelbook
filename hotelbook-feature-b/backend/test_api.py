#!/usr/bin/env python3
"""
Simple test script to verify the API is working
Run this after starting the server with: uvicorn app.main:app --reload
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000/api"

def test_api():
    print("🧪 Testing UTHBMS API...\n")
    
    # Test 1: Register a student
    print("1️⃣ Registering a student...")
    student_data = {
        "email": "test.student@university.edu",
        "username": "teststudent",
        "password": "password123",
        "full_name": "Test Student",
        "role": "student",
        "department": "Computer Science"
    }
    
    response = requests.post(f"{BASE_URL}/auth/register", json=student_data)
    if response.status_code == 201:
        print("✅ Student registered successfully")
        student_id = response.json()["id"]
    elif response.status_code == 400 and "already" in response.text:
        print("⚠️  Student already exists, continuing...")
        student_id = 1
    else:
        print(f"❌ Failed: {response.text}")
        return
    
    # Test 2: Login
    print("\n2️⃣ Logging in...")
    login_data = {
        "username": "teststudent",
        "password": "password123"
    }
    
    response = requests.post(
        f"{BASE_URL}/auth/login",
        data=login_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    if response.status_code == 200:
        token = response.json()["access_token"]
        print("✅ Login successful")
        print(f"🔑 Token: {token[:50]}...")
    else:
        print(f"❌ Failed: {response.text}")
        return
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 3: Create travel request
    print("\n3️⃣ Creating travel request...")
    start_date = datetime.now() + timedelta(days=30)
    end_date = start_date + timedelta(days=3)
    
    travel_request = {
        "purpose": "International Conference on AI",
        "destination": "Singapore",
        "travel_type": "international",
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "estimated_cost": 150000,
        "funding_source": "Research Grant",
        "project_code": "PROJ-2024-AI-001",
        "advance_required": 100000
    }
    
    response = requests.post(
        f"{BASE_URL}/travel-requests/",
        json=travel_request,
        headers=headers
    )
    
    if response.status_code == 201:
        request_data = response.json()
        request_id = request_data["id"]
        print("✅ Travel request created")
        print(f"📋 Request ID: {request_id}")
        print(f"📍 Destination: {request_data['destination']}")
        print(f"💰 Estimated Cost: ₹{request_data['estimated_cost']}")
    else:
        print(f"❌ Failed: {response.text}")
        return
    
    # Test 4: Get all requests
    print("\n4️⃣ Fetching all travel requests...")
    response = requests.get(f"{BASE_URL}/travel-requests/", headers=headers)
    
    if response.status_code == 200:
        requests_list = response.json()
        print(f"✅ Found {len(requests_list)} travel request(s)")
        for req in requests_list:
            print(f"   - ID {req['id']}: {req['purpose']} ({req['status']})")
    else:
        print(f"❌ Failed: {response.text}")
        return
    
    # Test 5: Submit request
    print("\n5️⃣ Submitting travel request for approval...")
    response = requests.post(
        f"{BASE_URL}/travel-requests/{request_id}/submit",
        headers=headers
    )
    
    if response.status_code == 200:
        updated_request = response.json()
        print("✅ Request submitted for approval")
        print(f"📊 Status: {updated_request['status']}")
    else:
        print(f"❌ Failed: {response.text}")
        return
    
    # Test 6: Register HOD and test approval
    print("\n6️⃣ Registering HOD for approval testing...")
    hod_data = {
        "email": "test.hod@university.edu",
        "username": "testhod",
        "password": "password123",
        "full_name": "Test HOD",
        "role": "hod",
        "department": "Computer Science"
    }
    
    response = requests.post(f"{BASE_URL}/auth/register", json=hod_data)
    if response.status_code in [201, 400]:
        print("✅ HOD registered/exists")
    
    # Login as HOD
    hod_login = {
        "username": "testhod",
        "password": "password123"
    }
    
    response = requests.post(
        f"{BASE_URL}/auth/login",
        data=hod_login,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    if response.status_code == 200:
        hod_token = response.json()["access_token"]
        hod_headers = {"Authorization": f"Bearer {hod_token}"}
        print("✅ HOD logged in")
    else:
        print(f"❌ Failed: {response.text}")
        return
    
    # View pending approvals
    print("\n7️⃣ Checking pending approvals as HOD...")
    response = requests.get(f"{BASE_URL}/approvals/pending", headers=hod_headers)
    
    if response.status_code == 200:
        pending = response.json()
        print(f"✅ Found {len(pending)} pending approval(s)")
    else:
        print(f"⚠️  No pending approvals or error: {response.status_code}")
    
    print("\n" + "="*50)
    print("🎉 All tests completed!")
    print("="*50)
    print("\n📖 Next steps:")
    print("   1. Visit http://localhost:8000/docs for interactive API")
    print("   2. Try creating more users with different roles")
    print("   3. Test the approval workflow")
    print("   4. Share with your team for feedback!")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API server!")
        print("   Make sure the server is running:")
        print("   uvicorn app.main:app --reload")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
