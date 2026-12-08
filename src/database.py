import polars as pl
from sqlalchemy import create_engine, Float, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

# 1. Definición de la Base declarativa (estándar 2.0)
class Base(DeclarativeBase):
    pass

# 2. Modelo ORM para la tabla de vinos procesados
class VinoProcesado(Base):
    __tablename__ = "df_procesado"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    tipo: Mapped[str] = mapped_column(String(20))
    fixed_acidity: Mapped[float] = mapped_column(Float)
    volatile_acidity: Mapped[float] = mapped_column(Float)
    citric_acid: Mapped[float] = mapped_column(Float)
    residual_sugar: Mapped[float] = mapped_column(Float)
    chlorides: Mapped[float] = mapped_column(Float)
    free_sulfur_dioxide: Mapped[float] = mapped_column(Float)
    total_sulfur_dioxide: Mapped[float] = mapped_column(Float)
    density: Mapped[float] = mapped_column(Float)
    ph: Mapped[float] = mapped_column(Float)
    sulphates: Mapped[float] = mapped_column(Float)
    alcohol: Mapped[float] = mapped_column(Float)
    quality: Mapped[int] = mapped_column(Integer)

    # Columnas derivadas creadas en Polars / DuckDB
    es_buena_calidad: Mapped[int] = mapped_column(Integer)
    promedio_alcohol_por_tipo: Mapped[float] = mapped_column(Float, nullable=True)
    ratio_acidez: Mapped[float] = mapped_column(Float, nullable=True)


# 3. Función para inicializar base y guardar el DataFrame de Polars
def guardar_en_sqlite(df_procesado: pl.DataFrame, db_path: str = "sqlite:///vinos.db"):
    """Crea las tablas e inserta los datos transformados usando SQLAlchemy 2.0."""
    engine = create_engine(db_path, echo=False)

    # Crear las tablas si no existen
    Base.metadata.create_all(engine)

    # Convertimos Polars a lista de diccionarios para inserción masiva
    registros = df_procesado.to_dicts()

    with Session(engine) as session:
        # bulk_insert_mappings es eficiente para pipelines de datos
        session.bulk_insert_mappings(VinoProcesado, registros)
        session.commit()

    print(f"Persistencia exitosa: {len(registros)} filas guardadas en {db_path}.")
