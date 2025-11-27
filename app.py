import streamlit as st
import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from deep_translator import GoogleTranslator
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import time
import io  # <--- IMPORTANTE: Necesario para generar Excels en memoria

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Analista de Cine AI", page_icon="🍿", layout="wide")

# --- GESTIÓN DEL ESTADO ---
if 'historial' not in st.session_state:
    st.session_state.historial = []

# Título y Sidebar
st.title("🍿 Sistema de Análisis de Sentimiento de Cine")
st.markdown("**Analista de Datos Virtual** | Exportación Inteligente a Excel")

st.sidebar.header("⚙️ Panel de Control")
st.sidebar.info("Modelo: Regresión Logística + TF-IDF (50k datos).")

# --- 1. CARGA Y ENTRENAMIENTO ---
@st.cache_resource
def entrenar_modelo():
    try:
        ruta = "C:/Users/barva/proyectos/python/IMDB Dataset.csv"
        df = pd.read_csv(ruta)
    except FileNotFoundError:
        st.error(f"❌ ERROR CRÍTICO: No se encontró el archivo en: {ruta}")
        return None, None, None, None

    def clean_text(text):
        if not isinstance(text, str): return ""
        html_pattern = re.compile('<.*?>')
        cleaned_text = re.sub(html_pattern, r'', text)
        cleaned_text = cleaned_text.lower()
        cleaned_text = re.sub(r'[^a-z\s]', r' ', cleaned_text)
        cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()
        return cleaned_text

    try:
        nltk.data.find('corpora/stopwords')
    except:
        nltk.download('stopwords')
    
    stop_words_english = set(stopwords.words('english'))
    custom_stopwords = {'movie', 'film', 'time', 'one', 'like', 'just', 'get', 'see', 'story', 'make', 'even', 'would'}
    all_stopwords = stop_words_english.union(custom_stopwords)

    def remove_stopwords(text):
        word_list = text.split()
        filtered_words = [word for word in word_list if word not in all_stopwords]
        return " ".join(filtered_words)

    with st.spinner('Inicializando el sistema...'):
        df['cleaned_review'] = df['review'].apply(clean_text)
        df['final_review'] = df['cleaned_review'].apply(remove_stopwords)
        df['sentiment_encoded'] = df['sentiment'].map({'negative': 0, 'positive': 1})

        X = df['final_review']
        y = df['sentiment_encoded']
        
        vectorizer = TfidfVectorizer(max_features=5000)
        X_vec = vectorizer.fit_transform(X)
        
        model = LogisticRegression(solver='liblinear', random_state=42)
        model.fit(X_vec, y)
        
    return model, vectorizer, all_stopwords, df

model, vectorizer, all_stopwords, df = entrenar_modelo()

# Función auxiliar
def procesar_texto_nuevo(texto, stopwords_set):
    html_pattern = re.compile('<.*?>')
    clean = re.sub(html_pattern, r'', str(texto))
    clean = re.sub(r'[^a-z\s]', ' ', clean.lower())
    clean = " ".join([w for w in clean.split() if w not in stopwords_set])
    return clean

# Función para convertir DataFrame a Excel en Memoria
def convertir_a_excel(df):
    output = io.BytesIO()
    # Usamos 'xlsxwriter' o 'openpyxl' como motor
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Resultados_Analisis')
    processed_data = output.getvalue()
    return processed_data

# --- 2. INTERFAZ ---

if model is not None:
    tab1, tab2, tab3 = st.tabs(["🤖 Predicción Individual", "📊 Dashboard", "📂 Carga Masiva (Excel/XML)"])

    # --- PESTAÑA 1: PREDICCIÓN INDIVIDUAL ---
    with tab1:
        st.header("Prueba en Tiempo Real")
        col_input, col_result = st.columns([1, 1])
        
        with col_input:
            input_usuario = st.text_area("Escribe tu reseña:", height=150)
            btn_analizar = st.button("Analizar Sentimiento", type="primary")

        if btn_analizar and input_usuario:
            try:
                traductor = GoogleTranslator(source='auto', target='en')
                texto_ingles = traductor.translate(input_usuario)
                msg_trans = f"Traducción: {texto_ingles}" if input_usuario.lower() != texto_ingles.lower() else ""
            except:
                texto_ingles = input_usuario
                msg_trans = "Sin conexión para traducir"

            clean = procesar_texto_nuevo(texto_ingles, all_stopwords)
            vec = vectorizer.transform([clean])
            pred = model.predict(vec)[0]
            prob = model.predict_proba(vec)[0].max() * 100
            resultado_texto = "POSITIVA" if pred == 1 else "NEGATIVA"
            
            st.session_state.historial.append({
                "Fecha": time.strftime("%H:%M:%S"),
                "Texto Original": input_usuario,
                "Predicción": resultado_texto,
                "Confianza": f"{prob:.1f}%"
            })

            with col_result:
                if msg_trans: st.info(f"🔄 {msg_trans}")
                if pred == 1:
                    st.success(f"### {resultado_texto} 👍")
                else:
                    st.error(f"### {resultado_texto} 👎")
                st.progress(int(prob))

        st.markdown("---")
        st.subheader("📋 Historial de Sesión")
        if len(st.session_state.historial) > 0:
            df_hist = pd.DataFrame(st.session_state.historial)
            st.dataframe(df_hist, use_container_width=True)
            
            # Exportar Historial a Excel
            excel_hist = convertir_a_excel(df_hist)
            st.download_button(
                label="📥 Descargar Historial en Excel",
                data=excel_hist,
                file_name="historial_sesion.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )

    # --- PESTAÑA 2: DASHBOARD ---
    with tab2:
        st.header("Estadísticas del Modelo")
        col_a, col_b = st.columns(2)
        with col_a:
            st.caption("Distribución")
            conteo = df['sentiment'].value_counts()
            fig_bar, ax_bar = plt.subplots()
            colores = ['#00CC96' if idx == 'positive' else '#FF4B4B' for idx in conteo.index]
            ax_bar.bar(conteo.index, conteo.values, color=colores)
            st.pyplot(fig_bar)
        with col_b:
            st.caption("Nube de Palabras (Positivas)")
            if st.button("Generar Nube"):
                text_pos = " ".join(df[df['sentiment']=='positive']['final_review'].sample(2000).values)
                wc = WordCloud(width=800, height=400, background_color='white').generate(text_pos)
                fig, ax = plt.subplots()
                ax.imshow(wc, interpolation='bilinear'); ax.axis('off')
                st.pyplot(fig)

    # --- PESTAÑA 3: CARGA MASIVA (ETL -> EXCEL) ---
    with tab3:
        st.header("📂 Procesamiento Masivo a Tabla")
        st.markdown("Convierte XML, CSV o Excel desordenado en un **Reporte Excel Limpio**.")
        
        uploaded_file = st.file_uploader("Sube tu archivo", type=["csv", "xlsx", "xml"])
        
        if uploaded_file is not None:
            try:
                # 1. LECTURA MULTI-FORMATO
                if uploaded_file.name.endswith('.csv'):
                    df_upload = pd.read_csv(uploaded_file)
                    st.success("✅ CSV detectado.")
                elif uploaded_file.name.endswith('.xlsx'):
                    df_upload = pd.read_excel(uploaded_file)
                    st.success("✅ Excel detectado.")
                elif uploaded_file.name.endswith('.xml'):
                    df_upload = pd.read_xml(uploaded_file)
                    st.success("✅ XML detectado y convertido a Tabla.")
                
                st.write("Vista previa:")
                st.dataframe(df_upload.head(3))

                # 2. PROCESAMIENTO
                col_texto = st.selectbox("Selecciona la columna con el texto:", df_upload.columns.tolist())

                if st.button("🚀 Generar Reporte Excel"):
                    with st.spinner("Analizando y formateando tabla..."):
                        predicciones = []
                        confianzas = []
                        acciones = []
                        
                        for texto in df_upload[col_texto]:
                            # Traducir si es necesario podría ir aquí, pero ralentiza mucho en masivo.
                            # Asumimos que la limpieza maneja el formato.
                            clean = procesar_texto_nuevo(str(texto), all_stopwords)
                            vec = vectorizer.transform([clean])
                            pred = model.predict(vec)[0]
                            prob = model.predict_proba(vec)[0].max() * 100
                            
                            res = "Positiva" if pred == 1 else "Negativa"
                            predicciones.append(res)
                            confianzas.append(f"{prob:.1f}%")
                            
                            # Lógica de Negocio en la tabla
                            if pred == 0 and prob > 80:
                                acciones.append("Contactar Urgente")
                            elif pred == 0:
                                acciones.append("Seguimiento")
                            elif pred == 1 and prob > 90:
                                acciones.append("Pedir Referido")
                            else:
                                acciones.append("Fidelizar")
                        
                        # Agregamos las columnas nuevas
                        df_upload['Predicción IA'] = predicciones
                        df_upload['Confianza'] = confianzas
                        df_upload['Acción Recomendada'] = acciones
                        
                        # Reordenamos para que las nuevas queden al principio (Mejor visualización)
                        cols = ['Predicción IA', 'Confianza', 'Acción Recomendada'] + [c for c in df_upload.columns if c not in ['Predicción IA', 'Confianza', 'Acción Recomendada']]
                        df_upload = df_upload[cols]
                        
                        st.success("¡Tabla generada con éxito!")
                        st.dataframe(df_upload.head())
                        
                        # 3. EXPORTACIÓN A EXCEL
                        excel_data = convertir_a_excel(df_upload)
                        
                        st.download_button(
                            label="📥 Descargar Reporte Final (.xlsx)",
                            data=excel_data,
                            file_name="reporte_analisis_completo.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                        )

            except Exception as e:
                st.error(f"Error procesando el archivo: {e}")

# Pie de página
st.markdown("---")
st.caption("🚀 Proyecto Full-Stack Data Science")