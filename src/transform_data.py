import pandas as pd
from pathlib import Path
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
path_name = Path(__file__).parent.parent / "data" / "weather_data.json"

columns_to_drop = ['weather', 'weather_icon', 'sys.type']
columns_names_to_rename = {
        "base": "base",
        "visibility": "visibility",
        "dt": "datetime",
        "timezone": "timezone",
        "id": "city_id", 
        "name": "city_name",
        "cod": "code",
        "coord.lon": "longitude",
        "coord.lat": "latitude",
        "main.temp": "temperature",
        "main.feels_like": "feels_like",
        "main.temp_min": "temp_min",
        "main.temp_max": "temp_max",
        "main.pressure": "pressure",
        "main.humidity": "humidity",
        "main.sea_level": "sea_level",
        "main.grnd_level": "grnd_level",
        "wind.speed": "wind_speed",
        "wind.deg": "wind_deg",
        "wind.gust": "wind_gust",
        "clouds.all": "clouds", 
        "sys.type": "sys_type",                 
        "sys.id": "sys_id",                
        "sys.country": "country",                
        "sys.sunrise": "sunrise",                
        "sys.sunset": "sunset",
        # weather_id, weather_main, weather_description 
    }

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

def rename_columns(df: pd.DataFrame, columns_names:dict[str, str]) -> pd.DataFrame:
    logging.info(f"\n→ Renomeando {len(columns_names)} colunas...")
    df = df.rename(columns=columns_names)
    logging.info("✓ Colunas renomeadas")
    return df 
    
def normalize_datetime_columns(df, columns_to_process):
    for name in columns_to_process:
        # Verificação defensiva: só processa se a coluna existir no DF
        if name in df.columns:
            df[name] = pd.to_datetime(df[name], unit='s', utc=True).dt.tz_convert('America/Sao_Paulo')
        else:
            print(f"Aviso: Coluna '{name}' não encontrada para normalização.")
    return df

def data_transformations():
    print("\n Iniciando transformações")
    df = create_dataframe(path_name)
    df = normalize_weather_columns(df)
    df = drop_columns(df, columns_to_drop)
    df = rename_columns(df, columns_names_to_rename)
    df = normalize_datetime_columns(df, columns_to_drop)
    logging.info("✓ Transformações concluídas\n")
    return df