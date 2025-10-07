import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("MARKETSTACK_API_KEY")
url = f"http://api.marketstack.com/v1/eod?access_key=api_key&symbols=TSLA&date_from=2025-06-27&date_to=2025-06-28"
# url = furl = f"http://api.marketstack.com/v1/eod?access_key=dc3b891138dd305438aaf8258835df0c&symbols=GOOGL"

# url = "http://api.marketstack.com/v1/intraday/latest?access_key=dc3b891138dd305438aaf8258835df0c&symbols=AAPL"

symbol = 'GOOGL'
api_url = f'https://api.api-ninjas.com/v1/stockprice?ticker={symbol}'

NINJAS_API_KEY = os.getenv("NINJAS_API_KEY")
response = requests.get(api_url, headers={'X-Api-Key': NINJAS_API_KEY})
if response.status_code == requests.codes.ok:
    print(json.dumps(response.json(),indent=4))
else:
    print("Error:", response.status_code, response.text)


# data = requests.get(url=url)

# print(json.dumps(data.json(), indent=4))