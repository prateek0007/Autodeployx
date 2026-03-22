import requests

BASE_URL = "http://127.0.0.1:8000"

def check(endpoint: str):
    url = f"{BASE_URL}{endpoint}"
    response = requests.get(url, timeout=5)
    print(f"{endpoint} -> {response.status_code} -> {response.text}")


if __name__ == "__main__":
    check("/")
    check("/health")
    check("/live")
    check("/ready")
