import requests
import json
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
api_key = '6ed359425675dc4cb869b5a7a6d4afa9'
url = f'https://api.openweathermap.org/data/2.5/weather?q=London&unit=metric&appid={api_key}'

def extract_weather_data(url:str) -> list:
    respose = requests.get(url)
    data = respose.json()

    if(respose.status_code != 200):
        logging.error(f"Failed to fetch data from {url}. Status code: {respose.status_code}")
        return []
    
    if not data:
        logging.warning(f"No data found at {url}.")
        return []

    output_path = 'data/weather_data.json'
    output_dirr = Path(output_path).parent
    output_dirr.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w') as file:
        json.dump(data, file, indent=4)

    return data

extract_weather_data(url)