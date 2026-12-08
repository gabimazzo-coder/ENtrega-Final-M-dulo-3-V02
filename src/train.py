import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

def cargar_datos_desde_db(db_path: str = "sqlite:///vinos.db") -> pd.DataFrame:
    """Lee los datos procesados directamente desde la base de datos."""
    engine = create_engine(db_path)
    # CORRECCIÓN: Apuntamos a la tabla correcta 'df_procesado' definida en el ORM
    query = "SELECT * FROM df_procesado"
    df = pd.read_sql(query, con=engine)
    return df

def entrenar_modelo(df: pd.DataFrame):
    if hasattr(df, "to_pandas"): df = df.to_pandas()
    """Entrena y optimiza un pipeline de clasificación con GridSearchCV."""
    # 1. Definición de Features (X) y Target (y)
    # Excluimos id y columnas derivadas directas del target
    features_drop = ["id", "quality", "es_buena_calidad"]
    # Nos aseguramos de eliminar columnas si existen en el DataFrame
    existing_drops = [col for col in features_drop if col in df.columns]
    X = df.drop(columns=existing_drops, errors="ignore")
   

    # Codificar variable categórica 'tipo' si no fue numérica
    if "tipo" in X.columns:
        X = pd.get_dummies(X, columns=["tipo"], drop_first=True)
    y = df["es_buena_calidad"]

    # 2. División train/test estratificada
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 3. Construcción del Pipeline de Scikit-Learn
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", RandomForestClassifier(random_state=42))
    ])

    # 4. Grilla de hiperparámetros para GridSearchCV
    param_grid = {
        "classifier__n_estimators": [50, 100],
        "classifier__max_depth": [None, 10, 20],
        "classifier__min_samples_split": [2, 5]
    }

    grid_search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid,
        cv=5,
        scoring="f1",
        n_jobs=-1
    )

    print("Entrenando con GridSearchCV...")
    grid_search.fit(X_train, y_train)

    # 5. Evaluación del mejor modelo
    best_model = grid_search.best_estimator_
    y_pred = best_model.predict(X_test)
    y_proba = best_model.predict_proba(X_test)[:, 1]

    print("\n--- Resultados del Modelo ---")
    print(f"Mejores parámetros: {grid_search.best_params_}")
    print("\nReporte de Clasificación:")
    print(classification_report(y_test, y_pred))
    print(f"ROC-AUC Score: {roc_auc_score(y_test, y_proba):.4f}")
    print("\nMatriz de Confusión:")
    print(confusion_matrix(y_test, y_pred))

    return best_model

if __name__ == "__main__":
    try:
        df_db = cargar_datos_desde_db()
    except Exception as e:
        print("La tabla no existe o la base de datos no está inicializada. Procesando y guardando datos...")
        # Intentamos importar las funciones anteriores para inicializar la BD si están en el namespace
        try:
            # CORRECCIÓN: Cambiamos 'datos' por 'df' que es el DataFrame cargado en celdas anteriores
            df_procesado = ejecutar_pipeline_procesamiento(df)
            guardar_en_sqlite(df_procesado)
            df_db = cargar_datos_desde_db()
        except NameError as ne:
            raise RuntimeError("Por favor, asegúrate de haber ejecutado las celdas de Ingesta, Polars/DuckDB y SQLAlchemy antes de correr esta celda.") from ne

    modelo_final = entrenar_modelo(df_db)

