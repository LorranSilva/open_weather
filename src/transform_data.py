import pandas as pd
from pathlib import Path
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
path_name = Path(__file__).parent.parent / "data" / "weather_data.json"

def create_dataframe(path_name:str) -> pd.DataFrame:

    logging.info("Creating DataFrame from json...")
    path = path_name

    if not Path(path).exists():
        raise FileNotFoundError(f"File {path} does not exist.")
    
    with open(path) as file:
        data = json.load(file)

    df = pd.json_normalize(data)

    logging.info(f"DataFrame created successfully. {len(df)} lines")
    return df

def normalize_weather_columns(df: pd.DataFrame) -> pd.DataFrame:
    logging.info("Normalizing weather columns...")
    df_weather = pd.json_normalize(df['weather'].apply(lambda x: x[0]))
    df_weather = df_weather.rename(columns={
        'id': 'weather_id',
        'main': 'weather_main',
        'description': 'weather_description',
        'icon': 'weather_icon'
    })

    df = pd.concat([df, df_weather], axis=1)
    logging.info("Weather columns normalized successfully.")
    return df

def drop_columns(df: pd.DataFrame, columns_to_drop: list[str]) -> pd.DataFrame:
    logging.info(f"Dropping columns: {columns_to_drop}...")
    df = df.drop(columns=columns_to_drop)
    logging.info("Columns dropped successfully.")
    return df