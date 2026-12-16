import os
from dotenv import load_dotenv
load_dotenv()

apiKey = os.getenv("ODDS_API_KEY")

ODDS_BASE_URL = "https://api.the-odds-api.com/v4"
