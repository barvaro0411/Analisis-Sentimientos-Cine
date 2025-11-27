# 1. Usar una imagen base de Python ligera (Linux)
FROM python:3.13-slim

# 2. Crear una carpeta de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar el archivo de requisitos e instalarlos
# (Hacemos esto primero para aprovechar la caché de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiar el resto de tu código (app.py y el CSV) dentro del contenedor
COPY . .

# 5. Decirle a Docker que la app usa el puerto 8501 (el de Streamlit)
EXPOSE 8501

# 6. El comando para arrancar la app cuando se encienda el contenedor
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]