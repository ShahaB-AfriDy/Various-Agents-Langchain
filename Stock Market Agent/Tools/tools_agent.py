from datetime import datetime, timedelta
import requests
import os
from langchain.tools import tool

@tool
def get_stock_market(symbol: str) -> str:
    """
    Tool to fetch the latest closing stock price using Marketstack API.
    """
    MARKETSTACK_API_KEY = os.getenv("MARKETSTACK_API_KEY")
    if not MARKETSTACK_API_KEY:
        return "❌ API key not found."

    today = datetime.today().date()
    yesterday = today - timedelta(days=2)

    url = (
        f"http://api.marketstack.com/v1/eod"
        f"?access_key={MARKETSTACK_API_KEY}"
        f"&symbols={symbol}"
        f"&date_from={yesterday}"
        f"&date_to={today}"
    )

    try:
        response = requests.get(url)
        data = response.json()
        return data
        # if "data" in data and len(data["data"]) > 0:
        #     latest = data["data"][0]
        #     date_str = latest["date"][:10]
        #     close_price = latest["close"]
        #     return f"{symbol.upper()} closed at ${close_price} on {date_str}."
        # else:
        #     return f"⚠️ No recent stock data found for {symbol.upper()}."
    
    except Exception as e:
        return f"🚨 Error: {str(e)}"



if __name__ == "__main__":
    import json
    a=get_stock_market("GOOGL")
    print(json.dumps(a,indent=2))