# 🎬 Sistema de Análisis de Sentimiento & Business Intelligence

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Sklearn-Machine%20Learning-orange?style=for-the-badge&logo=scikit-learn&logoColor=white)

Este proyecto es una aplicación **Full-Stack de Data Science** diseñada para analizar opiniones de clientes (feedback), detectar emociones y generar reportes estratégicos automatizados. 

Va más allá de un simple modelo predictivo: integra **Ingeniería de Datos (ETL)** para procesar múltiples formatos y **Lógica de Negocio** para la toma de decisiones.

## 🚀 Funcionalidades Principales

### 1. 🤖 Análisis con Inteligencia Artificial
- **Modelo:** Regresión Logística entrenada con vectores TF-IDF sobre 50,000 reseñas de IMDB.
- **Precisión:** ~89% de exactitud en datos de prueba.
- **Soporte Bilingüe:** Traducción automática integrada (Español ↔ Inglés) para analizar textos en cualquier idioma.

### 2. 💼 Business Intelligence (BI)
El sistema no solo dice "Positivo/Negativo", sino que sugiere acciones:
- **Detección de Churn:** Alerta crítica si un cliente está muy insatisfecho (Probabilidad > 80%).
- **Embajadores de Marca:** Identifica clientes felices para programas de fidelización.
- **Historial de Sesión:** Tabla acumulativa de análisis realizados.

### 3. 📂 ETL y Procesamiento Masivo
Capacidad para ingerir datos crudos, procesarlos y exportar reportes limpios.
- **Formatos Soportados:** CSV, Excel (.xlsx) y **XML**.
- **Limpieza Automática:** Eliminación de ruido HTML, signos y *stopwords*.
- **Exportación:** Generación de reportes finales en formato **Excel (.xlsx)** listos para la gerencia.

### 4. 📊 Dashboard Interactivo
- Visualización de la distribución de datos.
- Generación de **Nubes de Palabras (WordClouds)** dinámicas para entender los términos más frecuentes.

---

## 🛠️ Stack Tecnológico

* **Lenguaje:** Python 3.13
* **Interfaz Web:** Streamlit
* **Machine Learning:** Scikit-Learn (LogisticRegression, TfidfVectorizer)
* **Manipulación de Datos:** Pandas, Numpy
* **Procesamiento de Texto (NLP):** NLTK, Deep-Translator
* **Visualización:** Matplotlib, WordCloud
* **Manejo de Archivos:** OpenPyXL, Lxml, IO

---

## 💻 Instalación y Uso Local

Sigue estos pasos para ejecutar el proyecto en tu computadora:

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/barvaro0411/Analisis-Sentimientos-Cine.git](https://github.com/barvaro0411/Analisis-Sentimientos-Cine.git)
    cd Analisis-Sentimientos-Cine
    ```

2.  **Instalar dependencias:**
    Asegúrate de tener Python instalado y ejecuta:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Ejecutar la aplicación:**
    ```bash
    streamlit run app.py
    ```

4.  **Abrir en el navegador:**
    La aplicación se abrirá automáticamente en `http://localhost:8501`.

---

## 📂 Estructura del Proyecto

```text
Analisis-Sentimientos-Cine/
│
├── app.py                # Código principal de la aplicación (Frontend + Backend)
├── IMDB Dataset.csv      # Dataset de entrenamiento (No incluido en repo por peso, ver Kaggle)
├── requirements.txt      # Lista de librerías necesarias
├── README.md             # Documentación del proyecto
└── .gitignore            # Archivos ignorados por Git
🧪 Pruebas de Ejemplo
Prueba Individual
Input: "La atención fue pésima y el producto llegó roto."

Output: 🔴 NEGATIVA (Confianza: 98%) -> Alerta: Riesgo de Churn.

Prueba Masiva (XML)
El sistema acepta estructuras XML como:

XML

<licencias>
    <row>
        <paciente>Juan Perez</paciente>
        <relato>Me siento terrible, mucho dolor.</relato>
    </row>
</licencias>
📜 Créditos y Datos
Dataset Original: IMDB Dataset of 50K Movie Reviews en Kaggle.

Desarrollador: Álvaro (@barvaro0411)

Licencia: MIT

Proyecto desarrollado con fines educativos y de portafolio profesional.
