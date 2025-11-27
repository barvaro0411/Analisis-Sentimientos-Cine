# ==========================================================
# 0. LIBRERÍAS (IMPORTS)
# ==========================================================
import pandas as pd
import re
import nltk
import numpy as np
from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
# Nota: WordCloud y matplotlib se omiten en el script final para no requerir gráficos
#       pero son necesarios para el EDA (Análisis Exploratorio).

# ==========================================================
# 1. CARGA DEL DATASET Y PREPARACIÓN DE FUNCIONES
# ==========================================================

# RUTA DEL ARCHIVO: ¡ACTUALIZA ESTA LÍNEA CON LA RUTA CORRECTA EN TU PC!
RUTA_CSV = "C:/Users/barva/OneDrive/Escritorio/IMDB Dataset.csv"

try:
    df = pd.read_csv(RUTA_CSV)
    print(f"Dataset cargado con éxito desde: {RUTA_CSV}")
except FileNotFoundError:
    print(f"Error: No se encontró el archivo en la ruta {RUTA_CSV}. Verifique la ruta.")
    # Si falla la carga, el script termina aquí.
    exit()

# Definición de la función de limpieza de texto
def clean_text(text):
    html_pattern = re.compile('<.*?>')
    cleaned_text = re.sub(html_pattern, r'', text)
    cleaned_text = cleaned_text.lower()
    cleaned_text = re.sub(r'[^a-z\s]', r' ', cleaned_text)
    cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()
    return cleaned_text

# Definición de la función de eliminación de Stop Words
try:
    nltk.data.find('corpora/stopwords')
except:
    # Descarga de stopwords si aún no están
    nltk.download('stopwords')

stop_words_english = set(stopwords.words('english'))
# Stop words específicas identificadas en el EDA
custom_stopwords = {'movie', 'film', 'time', 'one', 'like', 'just', 'get', 'see', 'story', 'make', 'even', 'would'}
all_stopwords = stop_words_english.union(custom_stopwords)

def remove_stopwords(text):
    word_list = text.split()
    filtered_words = [word for word in word_list if word not in all_stopwords]
    return " ".join(filtered_words)

# ==========================================================
# 2. APLICACIÓN DE LA LIMPIEZA Y PREPROCESAMIENTO
# ==========================================================

# 1. Limpieza básica
df['cleaned_review'] = df['review'].apply(clean_text)

# 2. Eliminación de Stop Words
df['final_review'] = df['cleaned_review'].apply(remove_stopwords)

# 3. Codificación de la variable objetivo (Sentiment)
df['sentiment_encoded'] = df['sentiment'].map({'negative': 0, 'positive': 1})

print("\n--- Preprocesamiento completado. Vista de los datos listos ---")
print(df[['review', 'final_review', 'sentiment_encoded']].head())

# ==========================================================
# 3. MODELADO PREDICTIVO (MACHINE LEARNING)
# ==========================================================

# A. Preparar X (características) e y (objetivo)
X = df['final_review']
y = df['sentiment_encoded']

# B. Dividir los datos en entrenamiento (70%) y prueba (30%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# C. Vectorización (TF-IDF)
tfidf_vectorizer = TfidfVectorizer(max_features=5000)
X_train_vec = tfidf_vectorizer.fit_transform(X_train)
X_test_vec = tfidf_vectorizer.transform(X_test)

# D. Entrenamiento del Modelo (Regresión Logística)
model = LogisticRegression(solver='liblinear', random_state=42)
model.fit(X_train_vec, y_train)

print("\n--- Modelo de Regresión Logística entrenado con éxito. ---")

# ==========================================================
# 4. EVALUACIÓN Y RESULTADOS FINALES
# ==========================================================

# A. Hacer predicciones
y_pred = model.predict(X_test_vec)
accuracy = accuracy_score(y_test, y_pred)

print(f"\n--- RESULTADOS FINALES DEL PROYECTO DE ANÁLISIS ---")
print(f"Precisión (Accuracy) del Modelo: {accuracy:.4f}")

# B. Reporte de Clasificación
print("\nReporte de Clasificación (Precision, Recall, F1-Score):")
print(classification_report(y_test, y_pred, target_names=['Negative', 'Positive']))

# ==========================================================
# 5. PRUEBA MANUAL DE PREDICCIÓN (DEMOSTRACIÓN)
# ==========================================================

# Definición de la función de predicción para nuevas entradas
def predecir_sentimiento(nueva_reseña):
    limpio = clean_text(nueva_reseña)
    final = remove_stopwords(limpio)
    vector = tfidf_vectorizer.transform([final])
    prediccion = model.predict(vector)[0]
    resultado = "Positivo" if prediccion == 1 else "Negativo"
    probabilidad = model.predict_proba(vector)[0]
    confianza = f"{(probabilidad.max() * 100):.2f}%"
    return resultado, confianza, final

reseñas_prueba = [
    "This was a spectacular cinematic achievement, truly captivating and highly recommended.",
    "A dull, poorly written script and terrible acting. I regret watching this movie.",
    "The camera work was fine, but the narrative pacing was slow and confusing."
]

print("\n--- Prueba Manual de Predicciones ---")
for i, reseña in enumerate(reseñas_prueba):
    resultado, confianza, texto_final = predecir_sentimiento(reseña)

    print(f"\nReseña {i+1}: '{reseña[:60]}...'")
    print(f"   Predicción: ⭐ {resultado} ⭐")
    print(f"   Confianza: {confianza}")