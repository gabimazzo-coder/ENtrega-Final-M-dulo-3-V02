import os
import io
from pathlib import Path
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY", "")
API_BASE_URL = os.getenv("API_BASE_URL", "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality")

def extraer_dataset_vinos(guardar_local: bool = True) -> pd.DataFrame:
    """
    Descarga e ingesta los datasets completos de vinos tintos y blancos.
    Opcionalmente guarda una copia cruda en data/raw/ para trazabilidad y auditoría.
    """
    url_red = f"{API_BASE_URL}/winequality-red.csv"
    url_white = f"{API_BASE_URL}/winequality-white.csv"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    if API_KEY:
        headers["x-api-key"] = API_KEY

    # 1. Descarga vino tinto
    resp_red = requests.get(url_red, headers=headers, timeout=15)
    resp_red.raise_for_status()
    df_red = pd.read_csv(io.StringIO(resp_red.text), sep=";")
    df_red["tipo"] = "tinto"

    # 2. Descarga vino blanco
    resp_white = requests.get(url_white, headers=headers, timeout=15)
    resp_white.raise_for_status()
    df_white = pd.read_csv(io.StringIO(resp_white.text), sep=";")
    df_white["tipo"] = "blanco"

    # 3. Consolidación y normalización de nombres de columnas
    df_total = pd.concat([df_red, df_white], ignore_index=True)
    df_total.columns = [c.strip().lower().replace(" ", "_") for c in df_total.columns]

    # 4. Guardado del dataset crudo consolidado
    if guardar_local:
        carpeta_raw = Path("data/raw")
        carpeta_raw.mkdir(parents=True, exist_ok=True)  # Crea data/raw si no existe
        ruta_archivo = carpeta_raw / "vinos_crudos.csv"
        df_total.to_csv(ruta_archivo, index=False)
        print(f"Dataset crudo guardado en: {ruta_archivo}")

    return df_total

if __name__ == "__main__":
    df = extraer_dataset_vinos()
    print(f"Ingesta exitosa: {len(df)} registros obtenidos.")
    
