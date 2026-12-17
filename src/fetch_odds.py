import requests

from config import apiKey, ODDS_BASE_URL

def fetch_odds():

    url = f"{ODDS_BASE_URL}/sports/basketball_nba/odds"
    params = {
        "apiKey": apiKey,
        "regions": "us,eu",
        "markets": "h2h",
        "oddsFormat": "american",

    }
    res = requests.get(url, params = params, timeout = 10)

    res.raise_for_status()

   

    print(f"Got {len(res)} games.\n")
    print(res[0])
    print("Credits remaining: ", res.headers.get("x-requests-remaining"))
    return res.json


if __name__ == "__main__":

    odds = fetch_odds()

    if odds:
        print(odds[0])
