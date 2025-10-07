import requests
import csv
from io import StringIO
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

# API URL
url = f'https://www.alphavantage.co/query?function=LISTING_STATUS&apikey={API_KEY}'

# Request data
response = requests.get(url)
csv_data = response.text

# Parse CSV response
csv_reader = csv.DictReader(StringIO(csv_data))

# Extract symbol, name, and exchange for active stocks
symbol_data = [
    (row['symbol'], row['name'], row['exchange'])
    for row in csv_reader if row['status'] == 'Active'
]

# Save to CSV
output_file = 'symbol_list.csv'
with open(output_file, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Symbol', 'Company Name', 'Exchange'])  # Header
    writer.writerows(symbol_data)

print(f"Saved {len(symbol_data)} active symbols to {output_file}")
