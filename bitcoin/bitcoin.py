import sys
import requests

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    bitcoin_value = float(sys.argv[1])
except ValueError:
    print("Command-line argument is not a number")

try:
    response = requests.get(
        "https://rest.coincap.io/v3/assets/bitcoin?apiKey=0d33c38a3586e3ea2407c29cece77df8562f9fb54f1c43d8032f8e1c5e1dbfb6"
    )
    bitcoin_price = float(response.json()['data']['priceUsd'])
    result = bitcoin_value * bitcoin_price
    print(f"${result:,.4f}")
except requests.RequestException:
    pass
