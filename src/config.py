import os
from dotenv import load_dotenv
load_dotenv()

apiKey = os.getenv("ODDS_API_KEY")

ODDS_BASE_URL = "https://api.the-odds-api.com/v4"


SHARP_BOOK = "pinnacle"
SPORTS  = ["basketball_nba"]
REGIONS = ["us, eu"]
MARKETS = ["h2h"]
ODDS_FORMAT = "american"

SOFT_BOOKS = ["draftkings", "fanduel", "betmgm", "williamhill_us"]

EV_THRESHOLD = 0.02
STAKE = 100

DEVIG_METHOD = "shin"