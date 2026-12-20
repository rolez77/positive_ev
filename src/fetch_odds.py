import requests

from src.config import apiKey, ODDS_BASE_URL, REGIONS, MARKETS, ODDS_FORMAT

def fetch_odds():

    url = f"{ODDS_BASE_URL}/sports/basketball_nba/odds"
    params = {
        "apiKey": apiKey,
        "regions": REGIONS,
        "markets": MARKETS,
        "oddsFormat": ODDS_FORMAT,

    }
    res = requests.get(url, params = params, timeout = 10)

    res.raise_for_status()

   
    odds = res.json()

    print("Credits remaining: ", res.headers.get("x-requests-remaining"))
    return odds


if __name__ == "__main__":

    odds = fetch_odds()

    print(f"Got {len(odds)} games.\n")
    if odds:
        print(odds[0])
