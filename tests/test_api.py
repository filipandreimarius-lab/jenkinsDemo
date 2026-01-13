
import requests
import pytest

BASE = "https://httpbin.org"

def test_get_status_200():
    r = requests.get(f"{BASE}/status/200", timeout=10)
    assert r.status_code == 200

def test_get_json():
    r = requests.get(f"{BASE}/json", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert "slideshow" in data

def test_post_echo():
    payload = {"name": "jenkins", "type": "api-test"}
    r = requests.post(f"{BASE}/post", json=payload, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["json"] == payload
def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.


if __name__ == "__main__":
    pytest.main(["-q", "tests"])