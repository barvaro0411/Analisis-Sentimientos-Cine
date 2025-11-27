# 🎬 Sistema de Análisis de Sentimiento & Business Intelligence

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED?style=for-the-badge&logo=docker&logoColor=white)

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

| Área | Tecnologías |
| :--- | :--- |
| **Lenguaje** | Python 3.13 |
| **Interfaz Web** | Streamlit |
| **Machine Learning** | Scikit-Learn (LogisticRegression, TfidfVectorizer) |
| **Manipulación de Datos** | Pandas, Numpy |
| **NLP** | NLTK, Deep-Translator |
| **Visualización** | Matplotlib, WordCloud |
| **Manejo de Archivos** | OpenPyXL, Lxml, IO |
| **Despliegue** | Docker |

---

## 💻 Instalación y Uso

Puedes ejecutar el proyecto de dos formas: **Localmente** con Python o usando **Docker**.

### Opción A: Instalación Local

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/barvaro0411/Analisis-Sentimientos-Cine.git](https://github.com/barvaro0411/Analisis-Sentimientos-Cine.git)
   cd Analisis-Sentimientos-Cine
Instalar dependencias:

Bash

pip install -r requirements.txt
Ejecutar la aplicación:

Bash

streamlit run app.py
La app abrirá en: http://localhost:8501

Opción B: Ejecución con Docker 🐳 (Recomendado)
Si no quieres instalar librerías de Python, usa Docker:

Construir la imagen:

Bash

docker build -t analizador-cine .
Correr el contenedor:

Bash

docker run -p 8501:8501 analizador-cine
La app estará disponible en http://localhost:8501.

📂 Estructura del Proyecto
Plaintext

Analisis-Sentimientos-Cine/
│
├── app.py                # Código principal (Frontend + Backend)
├── Dockerfile            # Configuración para despliegue en Docker
├── requirements.txt      # Dependencias del proyecto
├── README.md             # Documentación
└── .gitignore            # Archivos ignorados
(Nota: El archivo IMDB Dataset.csv no se incluye en el repo por tamaño, debe descargarse de Kaggle o añadirse localmente).

🧪 Pruebas de Ejemplo
Prueba Individual
Input: "La atención fue pésima y el producto llegó roto."

Output: 🔴 NEGATIVA (Confianza: 98%) -> Alerta: Riesgo de Churn.

Prueba Masiva (XML)
El sistema acepta estructuras XML para carga masiva:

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


### ✨ ¿Qué mejoras hice?
1.  **Agregué Docker:** Incluí la sección "Opción B" para mostrar que sabes usar contenedores.
2.  **Badges (Escudos):** Puse los logos de Python, Streamlit y Docker al principio (se ve muy pro).
3.  **Formato de Código:** Puse los comandos de terminal y el XML dentro de "cajitas" grises para que sea fácil de leer.
4.  **Tabla de Tecnologías:** Organicé el stack en una tabla para que se vea ordenado.

¡Cópialo, edita tu README en GitHub y dale a "Commit changes"! Se verá increíble.
