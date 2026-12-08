import sys

import requests 

from datetime import date, timedelta


API_URL = "https://api.nbp.pl/api/exchangerates/tables/A/?format=json"

def fetch_table_a():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()[0]



def fetch_tables(start_date, end_date):
    range_url = f"https://api.nbp.pl/api/exchangerates/tables/A/{start_date}/{end_date}/?format=json"
    response = requests.get(range_url, timeout=10)
    if response.status_code == 404:
        return []
    
    response.raise_for_status()
    return response.json()



def split_range(start_date, end_date):
    start_date = date.fromisoformat(start_date)
    end_date = date.fromisoformat(end_date)
    chunk_start = start_date
    chunks = []
    while chunk_start <= end_date:
        chunk_end = min(chunk_start + timedelta(days=92), end_date)
        chunks.append((chunk_start, chunk_end))
        chunk_start = chunk_end + timedelta(days=1)
    return chunks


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