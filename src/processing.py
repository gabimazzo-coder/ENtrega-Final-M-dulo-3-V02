import polars as pl
import duckdb
import pandas as pd

def procesar_con_polars(df_pandas: pd.DataFrame) -> pl.DataFrame:
    """Convierte a Polars, limpia nulos, castea tipos y genera variables derivadas."""
    # Convertir a DataFrame de Polars
    df_pl = pl.from_pandas(df_pandas)

    # Transformaciones analíticas con Polars
    df_procesado = df_pl.with_columns([
        # Asegurar tipos numéricos consistentes
        pl.col("alcohol").cast(pl.Float64),
        pl.col("quality").cast(pl.Int64),
        # Variable objetivo para clasificación (por ej: vino de alta calidad >= 7)
        (pl.col("quality") >= 7).cast(pl.Int64).alias("es_buena_calidad"),
        # Categorización o estandarización
        pl.col("tipo").cast(pl.Categorical)
    ]).drop_nulls()

    return df_procesado

def transformar_con_duckdb(df_polars: pl.DataFrame) -> pl.DataFrame:
    """Aplica agregaciones y transformaciones SQL eficientes usando DuckDB sobre Polars."""
    # DuckDB puede consultar directamente DataFrames de Polars en memoria sin copia
    query = """
    SELECT
        *,
        AVG(alcohol) OVER (PARTITION BY tipo) AS promedio_alcohol_por_tipo,
        fixed_acidity / NULLIF(volatile_acidity, 0) AS ratio_acidez
    FROM df_polars
    """

    # Ejecuta en DuckDB y devuelve el resultado a Polars
    resultado_pl = duckdb.query(query).pl()
    return resultado_pl

def ejecutar_pipeline_procesamiento(df_crudo: pd.DataFrame) -> pl.DataFrame:
    """Orquestación del procesamiento."""
    df_limpio = procesar_con_polars(df_crudo)
    df_final = transformar_con_duckdb(df_limpio)
    return df_final
