"""
My Protected Tool - client
Users run this file. The core logic runs on a secure server.
"""
import os
import sys
import requests

# Set this to your deployed server URL
API_URL = os.getenv("MYTOOL_API_URL", "https://your-server.onrender.com")
TIMEOUT = 30


def get_license_key() -> str:
    key = os.getenv("MYTOOL_LICENSE_KEY") or input("Enter your license key: ").strip()
    if not key:
        print("License key is required.")
        sys.exit(1)
    return key


def run_remote(license_key: str, payload: dict) -> dict:
    try:
        response = requests.post(
            f"{API_URL}/run",
            headers={"X-API-Key": license_key},
            json=payload,
            timeout=TIMEOUT,
        )
    except requests.RequestException as e:
        raise SystemExit(f"Could not reach the server: {e}")

    if response.status_code == 401:
        raise SystemExit("Invalid or expired license key.")
    if response.status_code != 200:
        raise SystemExit(f"Server error {response.status_code}: {response.text}")

    return response.json()


def main():
    print("=== My Protected Tool ===")
    license_key = get_license_key()

    text = input("Enter your input: ").strip()
    result = run_remote(license_key, {"text": text})

    print("\nResult:")
    print(result.get("answer", result))


if __name__ == "__main__":
    main()
