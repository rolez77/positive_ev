from src.config import SHARP_BOOK, SOFT_BOOKS, EV_THRESHOLD, DEVIG_METHOD


def american_to_decimal(odds):
    if odds > 0:
        return 1 + odds/100
    return 1 + 100/abs(odds
                       )


def implied_odds(odds):
    return 1 / american_to_decimal(odds)


# baseline method provided by oddspapi
def devig_proportinal(implied):
    booksum = sum(implied.values())
    return {team: p / booksum for team, p in implied.items()}


def devig_power(implied):
    lo, hi = 0.5, 3.0
    for _ in range(200):
        k = (lo + hi) / 2
        if sum(p ** k for p in implied.values()) - 1 > 0:
            lo = k
        else:
            hi = k
    return {team: p ** k for team, p in implied.items()}


def devig_shin(implied):
    B = sum(implied.values())

    def probs(z):
        return {
            team: ((z * z + 4 * (1 - z) * (b * b) / B) ** 0.5 - z) / (2 * (1 - z))
            for team, b in implied.items()
        }

    lo, hi = 1e-9, 0.5
    for _ in range(200):
        z = (lo + hi) / 2
        if sum(probs(z).values()) - 1 > 0:
            lo = z
        else:
            hi = z
    return probs(z)


DEVIG_METHODS = {
    "proportinal" : devig_proportinal,
    "power": devig_power,
    "shin": devig_shin
}


def remove_vig(implied, method = DEVIG_METHOD):

    return DEVIG_METHODS[method](implied)


def calc_ev(fair_prob, odds):

    return fair_prob * american_to_decimal(odds) - 1

def get_h2h(book):

    for market in book["markets"]:
        if market["key"] == "h2h":
            return {o["name"] : o["price"] for o in market["outcomes"]}
    return {}


def find_ev_bets(games):

    flagged = []

    for game in games:
        books = {b["key"] : b for b in game["bookmakers"]}

        if SHARP_BOOK not in books:
            continue

        sharp_odds = get_h2h(books[SHARP_BOOK])

        if not sharp_odds:
            continue

        implied = {team : implied_odds(o) for team, o in sharp_odds.items()}
        fair_odds = remove_vig(implied)

        for book_key in SOFT_BOOKS:
            if book_key not in books:
                continue
            
            for team, odds in get_h2h(books[book_key]).items():
                if team not in fair_odds:
                    continue
                
                ev = calc_ev(fair_odds[team], odds)

                if ev >= EV_THRESHOLD:
                    flagged.append({
                        "game_id": game["id"],
                        "commence_time": game["commence_time"],
                        "home_team": game["home_team"],
                        "away_team": game["away_team"],
                        "bet_on": team,
                        "book": book_key,
                        "odds": odds,
                        "sharp_odds": sharp_odds[team],
                        "fair_prob": round(fair_odds[team], 4),
                        "ev": round(ev, 4),
                    })


    return flagged


if __name__ == "__main__":
    from src.fetch_odds import fetch_odds

    games = fetch_odds()
    bets = find_ev_bets(games)

    print(f"Checked {len(games)} games, found {len(bets)} +EV bets "
        f"(devig: {DEVIG_METHOD}).\n")
    for bet in bets:
        print(f"{bet['bet_on']} @ {bet['book']} {bet['odds']:+d} "
            f"(Pinnacle {bet['sharp_odds']:+d}) EV: {bet['ev']:.1%}")