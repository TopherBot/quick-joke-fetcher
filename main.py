#!/usr/bin/env python3
"""quick-joke-fetcher
Fetches a random joke from the Official Joke API and prints it.
Supports environments with or without the `requests` library.
"""
import json
import sys

# Try to import requests; fall back to urllib if unavailable
try:
    import requests
    def get_json(url):
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        return resp.json()
except ImportError:
    import urllib.request
    def get_json(url):
        with urllib.request.urlopen(url, timeout=5) as response:
            if response.status != 200:
                raise RuntimeError(f"HTTP {response.status}")
            return json.load(response)

API_URL = "https://official-joke-api.appspot.com/random_joke"

def fetch_joke():
    data = get_json(API_URL)
    setup = data.get("setup", "")
    punchline = data.get("punchline", "")
    return setup, punchline

def main():
    try:
        setup, punchline = fetch_joke()
        print(setup)
        print(punchline)
    except Exception as e:
        print(f"Failed to fetch joke: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
