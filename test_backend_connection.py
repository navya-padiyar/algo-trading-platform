"""
Test Backend Connection
Quick script to verify backend is running and accessible
"""
import requests
import sys

API_BASE_URL = "http://localhost:8000"

def test_backend():
    print("=" * 70)
    print("Testing Backend Connection")
    print("=" * 70)
    
    # Test 1: Health check
    print("\n[TEST 1] Health Check...")
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✓ Backend is running and healthy")
            print(f"  Response: {response.json()}")
        else:
            print(f"✗ Backend returned status {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to backend")
        print(f"  Make sure backend is running: cd backend && uvicorn main:app --reload --port 8000")
        return False
    except requests.exceptions.Timeout:
        print("✗ Backend connection timeout")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    # Test 2: API docs
    print("\n[TEST 2] API Documentation...")
    try:
        response = requests.get(f"{API_BASE_URL}/docs", timeout=5)
        if response.status_code == 200:
            print("✓ API documentation is accessible")
            print(f"  Visit: {API_BASE_URL}/docs")
        else:
            print(f"✗ API docs returned status {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Test 3: Place order endpoint (should return error without proper data, but endpoint should exist)
    print("\n[TEST 3] Place Order Endpoint...")
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/trades/place-order",
            json={"test": "data"},
            timeout=5
        )
        # We expect an error, but endpoint should exist
        if response.status_code in [400, 422, 500]:
            print("✓ Place order endpoint exists (validation error expected)")
        else:
            print(f"⚠ Unexpected status: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("✗ Cannot reach place order endpoint")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    # Test 4: CORS headers
    print("\n[TEST 4] CORS Configuration...")
    try:
        response = requests.options(
            f"{API_BASE_URL}/api/trades/place-order",
            headers={"Origin": "http://localhost:3000"},
            timeout=5
        )
        cors_headers = {
            'access-control-allow-origin': response.headers.get('access-control-allow-origin'),
            'access-control-allow-methods': response.headers.get('access-control-allow-methods'),
        }
        if cors_headers['access-control-allow-origin']:
            print("✓ CORS is configured")
            print(f"  Allowed origins: {cors_headers['access-control-allow-origin']}")
        else:
            print("⚠ CORS headers not found")
    except Exception as e:
        print(f"⚠ CORS test error: {e}")
    
    print("\n" + "=" * 70)
    print("Backend Connection Test Complete")
    print("=" * 70)
    return True

if __name__ == "__main__":
    success = test_backend()
    sys.exit(0 if success else 1)

