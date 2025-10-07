import requests
from dotenv import load_dotenv
import os
import csv
from io import StringIO

load_dotenv()

# replace the "demo" apikey below with your own key from https://www.alphavantage.co/support/#api-key

# replace the "demo" apikey below with your own key from https://www.alphavantage.co/support/#api-key
url = f'https://www.alphavantage.co/query?function=CURRENCY_EXCHANGE_RATE&from_currency=BTC&to_currency=EUR&apikey={os.getenv("ALPHA_VANTAGE_API_KEY")}'
url = f'https://www.alphavantage.co/query?function=OVERVIEW&symbol=google&apikey={os.getenv("ALPHA_VANTAGE_API_KEY")}'
url = f'https://www.alphavantage.co/query?function=LISTING_STATUS&apikey={os.getenv("ALPHA_VANTAGE_API_KEY")}'

import requests

# Replace 'demo' with your own API key from https://www.alphavantage.co/support/#api-key
url = f'https://www.alphavantage.co/query?function=OVERVIEW&symbol=TSLA&apikey={os.getenv("ALPHA_VANTAGE_API_KEY")}'
response = requests.get(url)
data = response.json()

print(data)
