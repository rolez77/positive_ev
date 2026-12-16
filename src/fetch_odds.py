import requests

from config import apiKey, ODDS_BASE_URL

url = f"{ODDS_BASE_URL}/sports/basketball_nba/odds"
params = {
    "apiKey": apiKey,
    "regions": "us,eu",
    "markets": "h2h",
    "oddsFormat": "american",

}
res = requests.get(url, params = params, timeout = 10)

res.raise_for_status()

odds = res.json()

print(f"Got {len(odds)} games.\n")
print(odds[0])
print("Credits remaining: ", res.headers.get("x-requests-remaining"))