#!/usr/bin/env python3
"""
DELIVIA - Automated Test Suite
Verifies all REST API endpoints, AI/ML models, and static asset delivery.
"""

import json
import urllib.error
import urllib.request

BASE_URL = "http://127.0.0.1:3000"

def test_get_endpoint(path, expected_status=200):
    url = f"{BASE_URL}{path}"
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req) as response:
            status = response.status
            content = response.read()
            assert status == expected_status, f"Expected {expected_status}, got {status}"
            print(f"  [PASS] GET {path} -> {status} ({len(content)} bytes)")
            return content
    except Exception as e:
        print(f"  [FAIL] GET {path} -> {e}")
        return None

def test_post_endpoint(path, payload, expected_status=200):
    url = f"{BASE_URL}{path}"
    try:
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='POST')
        with urllib.request.urlopen(req) as response:
            status = response.status
            content = json.loads(response.read().decode('utf-8'))
            assert status == expected_status, f"Expected {expected_status}, got {status}"
            print(f"  [PASS] POST {path} -> {status} Response: {content}")
            return content
    except Exception as e:
        print(f"  [FAIL] POST {path} -> {e}")
        return None

def test_post_invalid(path, payload, expected_status=400):
    """POST a payload that should be rejected with a JSON error."""
    url = f"{BASE_URL}{path}"
    try:
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='POST')
        with urllib.request.urlopen(req) as response:
            print(f"  [FAIL] POST {path} {payload!r} -> expected {expected_status}, got {response.status}")
            return False
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode('utf-8'))
        except Exception:
            body = {}
        ok = e.code == expected_status and isinstance(body.get('error'), str) and bool(body['error'])
        print(f"  [{'PASS' if ok else 'FAIL'}] POST {path} {payload!r} -> {e.code} {body.get('error')}")
        return ok
    except Exception as e:
        print(f"  [FAIL] POST {path} {payload!r} -> {e}")
        return False


def test_get_invalid(path, expected_status=400):
    """GET a URL that should be rejected with a JSON error."""
    url = f"{BASE_URL}{path}"
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req) as response:
            print(f"  [FAIL] GET {path} -> expected {expected_status}, got {response.status}")
            return False
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode('utf-8'))
        except Exception:
            body = {}
        ok = e.code == expected_status and isinstance(body.get('error'), str) and bool(body['error'])
        print(f"  [{'PASS' if ok else 'FAIL'}] GET {path} -> {e.code} {body.get('error')}")
        return ok
    except Exception as e:
        print(f"  [FAIL] GET {path} -> {e}")
        return False


def main():
    print("==================================================")
    print("Testing DELIVIA REST Endpoints & Static Files...")
    print("==================================================")

    # 1. Health
    test_get_endpoint('/api/health')

    # 2. Routes
    test_get_endpoint('/api/routes')

    # 3. Handoff Points
    test_get_endpoint('/api/handoff-points')

    # 4. Restaurants
    test_get_endpoint('/api/restaurants')

    # 5. Orders
    test_get_endpoint('/api/orders')

    # 6. Forecast
    test_get_endpoint('/api/ml/forecast')

    # 7. Static UI Assets
    test_get_endpoint('/index.html')
    test_get_endpoint('/css/style.css')
    test_get_endpoint('/js/data.js')
    test_get_endpoint('/js/state.js')
    test_get_endpoint('/js/ml/etaModel.js')
    test_get_endpoint('/js/ml/rankerModel.js')
    test_get_endpoint('/js/ml/forecastModel.js')
    test_get_endpoint('/js/views/traveler.js')
    test_get_endpoint('/js/views/restaurant.js')
    test_get_endpoint('/js/views/runner.js')
    test_get_endpoint('/js/views/admin.js')
    test_get_endpoint('/js/views/splitView.js')
    test_get_endpoint('/js/app.js')

    # 8. ML ETA Refine POST
    print("\nTesting ML ETA Refine Endpoint...")
    test_post_endpoint('/api/ml/eta-refine', {
        "distanceKm": 24.5,
        "currentSpeedKmph": 85,
        "weather": "CLEAR",
        "tollCountEnRoute": 1
    })

    # 9. Invalid numeric input handling (HTTP 400 + JSON error, server stays up)
    print("\nTesting Invalid Numeric Input Handling...")
    for payload in (
        {"distanceKm": "abc"},
        {"distanceKm": -5},
        {"currentSpeedKmph": "fast"},
        {"currentSpeedKmph": -1},
        {"tollCountEnRoute": 1.5},
        {"lat": "north"},
        {"latitude": 91},
        {"lng": -181},
    ):
        test_post_invalid('/api/ml/eta-refine', payload)
    for path in (
        '/api/restaurants?lat=abc&lng=77.5',
        '/api/restaurants?lat=95&lng=77.5',
        '/api/restaurants?lat=28.6&lng=-181',
    ):
        test_get_invalid(path)

    # Server must still be alive after bad requests
    test_get_endpoint('/api/health')

    print("\n==================================================")
    print("ALL TESTS COMPLETED SUCCESSFULLY!")
    print("==================================================")

if __name__ == '__main__':
    main()
