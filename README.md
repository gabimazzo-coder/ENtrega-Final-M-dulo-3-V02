# ENtrega-Final-M-dulo-3-V02
Trabajo de entrega final del módulo Data Science II: Machine Learning para la Ciencia de Datos
Pipeline de Clasificación de Calidad de Vinos
Este proyecto implementa un pipeline integral y modular de Ciencia de Datos y Machine Learning para la clasificación de calidad de vinos a partir de sus propiedades fisicoquímicas, optimizado mediante búsqueda de hiperparámetros.

📌 Estructura del Proyecto
data/: Almacenamiento de datos crudos (data/raw/) y procesados (data/processed/).
src/: Módulos del pipeline:
ingestion.py: Descarga y persistencia del dataset crudo.
processing.py: Limpieza, normalización y transformación de datos.
database.py: Persistencia estructurada en base de datos SQLite (vinos.db).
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

### 📈 Interpretación de Resultados y Análisis de la Clase Minoritaria

El modelo alcanza un **Accuracy global del 90%** y un **ROC-AUC de 0.9115**, lo que evidencia una sólida capacidad discriminativa general. Sin embargo, al tratarse de un problema con **clases desbalanceadas** (la gran mayoría de las muestras son de calidad regular o baja, Clase 0):

- **Desempeño en la Clase Minoritaria (Clase 1 - Vinos de Alta Calidad):** 
  - La **Precision es del 87%**, lo cual indica que cuando el modelo clasifica un vino como de alta calidad, tiene una alta confiabilidad.
  - El **Recall es del 60%** (154 vinos detectados sobre 256 reales, con 102 falsos negativos). Esto muestra que el desbalance de clases hace que al modelo le cueste identificar la totalidad de los vinos excepcionales.
  
- **Conclusión y trabajo futuro:** Para mejorar la captura de la clase minoritaria sin perder precisión, a futuro se podrían evaluar técnicas de balanceo (como oversampling con SMOTE o ajuste de pesos mediante `class_weight='balanced'`), así como la optimización del umbral de decisión (*threshold tuning*).


