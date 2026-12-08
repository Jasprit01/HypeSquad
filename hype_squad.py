"""
HypeSquad Changer (Python)

Changes the HypeSquad house of your own Discord account.

Usage:
    pip install requests
    python hype_squad.py            # asks for token and house
    python hype_squad.py 2          # house 2, token asked safely (hidden input)

Token: set the DISCORD_TOKEN environment variable, or type it when asked.
Never hardcode your token in this file and never share it with anyone.
"""

import os
import sys
import time
from getpass import getpass

import requests

API_URL = "https://discord.com/api/v9/hypesquad/online"

HOUSES = {
    1: "Bravery",
    2: "Brilliance",
    3: "Balance",
}


def get_house() -> int:
    if len(sys.argv) > 1:
        raw = sys.argv[1]
    else:
        print("1 = Bravery, 2 = Brilliance, 3 = Balance")
        raw = input("House ID: ").strip()
    if not raw.isdigit() or int(raw) not in HOUSES:
        sys.exit("Invalid house. Use 1, 2 or 3.")
    return int(raw)


def get_token() -> str:
    token = os.environ.get("DISCORD_TOKEN") or getpass("Discord token (hidden): ")
    token = token.strip().strip('"')
    if not token:
        sys.exit("No token given.")
    return token


def change_house(token: str, house_id: int) -> None:
    headers = {
        "Authorization": token,
        "Content-Type": "application/json",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
        ),
    }

    for attempt in range(2):
        try:
            res = requests.post(
                API_URL, headers=headers, json={"house_id": house_id}, timeout=15
            )
        except requests.RequestException as e:
            sys.exit(f"Network error: {e}")

        if res.status_code in (200, 204):
            print(f"Done! HypeSquad changed to {HOUSES[house_id]}.")
            return

        if res.status_code == 429 and attempt == 0:
            wait = res.json().get("retry_after", 5)
            print(f"Rate limited. Retrying in {wait} seconds...")
            time.sleep(float(wait) + 0.5)
            continue

        if res.status_code == 401:
            sys.exit("401 Unauthorized: token is invalid or expired.")

        sys.exit(f"Failed ({res.status_code}): {res.text}")


if __name__ == "__main__":
    house = get_house()
    change_house(get_token(), house)
