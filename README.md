# ENtrega-Final-M-dulo-3-V02
Trabajo de entrega final del módulo Data Science II: Machine Learning para la Ciencia de Datos
Pipeline de Clasificación de Calidad de Vinos
Este proyecto implementa un pipeline integral y modular de Ciencia de Datos y Machine Learning para la clasificación de calidad de vinos a partir de sus propiedades fisicoquímicas, optimizado mediante búsqueda de hiperparámetros.

📌 Estructura del Proyecto
data/: Almacenamiento de datos crudos (data/raw/) y procesados (data/processed/).
src/: Módulos del pipeline:
ingestion.py: Descarga y persistencia del dataset crudo.
processing.py: Limpieza, normalización y transformación de datos.
storage.py: Persistencia estructurada en base de datos SQLite (vinos.db).
train.py: Entrenamiento del modelo, optimización con GridSearchCV y evaluación.
main.py: Orquestador principal que ejecuta el pipeline end-to-end.
requirements.txt: Dependencias del entorno de ejecución.
🚀 Requisitos e Instalación
Clonar el repositorio: git clone https://github.com/tu-usuario/ENtrega-Final-M-dulo-3-V02.git cd ENtrega-Final-M-dulo-3-V02

Instalar las dependencias: pip install -r requirements.txt

⚙️ Ejecución del Pipeline
Para ejecutar el pipeline completo de punta a punta (ingesta, procesamiento, persistencia en SQLite y entrenamiento), ejecutá:

python main.py

El orquestador realizará automáticamente:

Ingesta y guardado del archivo crudo en data/raw/vinos_crudos.csv.
Procesamiento, limpieza y tratamiento de datos.
Persistencia de 6497 registros en la base SQLite vinos.db.
Entrenamiento con RandomForestClassifier y optimización mediante GridSearchCV.
📊 Resultados y Métricas del Modelo
Mejores Hiperparámetros (GridSearchCV):

n_estimators: 100
max_depth: 20
min_samples_split: 2
Métricas Globales:

Accuracy: 0.90
ROC-AUC Score: 0.9115
Matriz de Confusión:

[1020, 24]
[102, 154]
Reporte de Clasificación:

Clase 0: Precision 0.91 | Recall 0.98 | F1-score 0.94
Clase 1: Precision 0.87 | Recall 0.60 | F1-score 0.71

