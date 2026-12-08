# main.py
from src.ingesta import extraer_dataset_vinos
from src.processing import limpiar_datos
from src.database import guardar_en_db
from src.train import entrenar_modelo

def run_pipeline():
    print("1. Iniciando ingesta...")
    df_raw = obtener_datos()

    print("2. Procesando y transformando datos...")
    df_clean = limpiar_datos(df_raw)

    print("3. Persistiendo en base de datos...")
    guardar_en_db(df_clean)

    print("4. Entrenando modelo de Machine Learning...")
    metricas = entrenar_modelo(df_clean)
    print(f"Pipeline completado con éxito. Métricas: {metricas}")

if __name__ == "__main__":
    run_pipeline()
