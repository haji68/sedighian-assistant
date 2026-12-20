
import os
import time
import json
import requests

TOKEN = os.getenv("RUBIKA_TOKEN")

if not TOKEN:
    raise RuntimeError("RUBIKA_TOKEN is not set")

BASE_URL = f"https://botapi.rubika.ir/v3/{TOKEN}"

def call_api(method, data=None):
    url = f"{BASE_URL}/{method}"
    response = requests.post(url, json=data or {}, timeout=30)
    response.raise_for_status()
    return response.json()

def main():
    print("Sedighian Assistant started")

    # Test the bot connection
    result = call_api("getMe")
    print("Bot connection:", json.dumps(result, ensure_ascii=False))

    # Read incoming updates
    while True:
        try:
            result = call_api("getUpdates", {"limit": 10})
            print("Updates:", json.dumps(result, ensure_ascii=False))

        except Exception as error:
            print("Connection error:", str(error))

        time.sleep(5)

if __name__ == "__main__":
    main()
