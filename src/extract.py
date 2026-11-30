import sys

import requests 



API_URL = "https://api.nbp.pl/api/exchangerates/tables/A/?format=json"

def fetch_table_a():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()[0]

if __name__ == "__main__":
    try: 
        table = fetch_table_a()
    except requests.exceptions.ConnectionError:
        print("No internet connection")
        sys.exit(1)
    except requests.exceptions.Timeout:
        print("Request timed out")
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f'Server responded with error: {e}')
        sys.exit(1)

    print(f'NBP table A, date: {table["effectiveDate"]}')
    for rate in table["rates"]:
        print(f'{rate["code"]:<5}{rate["mid"]:>10.4f}    {rate["currency"]}')