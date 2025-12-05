# dashboard/Dockerfile
# Dockerfile para construir la aplicación Streamlit (Dashboard)
# Utiliza la imagen base de Python

FROM python:3.11-slim

# Establecer la carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiar el archivo de requisitos.
# Nota: La instrucción COPY requiere que requirements.txt esté en el contexto de la construcción.
# Como el context en docker-compose.yml es la raíz del proyecto (..), y luego volvemos a /app
# debemos copiarlo desde el contexto raíz.
COPY requirements.txt .

# Instalar las dependencias de Python (Streamlit, SQLAlchemy, Pandas, etc.)
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del Dashboard (app.py, pages/, utilidades)
# La instrucción COPY . . copia todo desde el contexto de construcción (./dashboard/)
# a la carpeta de trabajo (/app) dentro del contenedor.
COPY . .

# Comando de ejecución
# Inicia la aplicación Streamlit. Es CRÍTICO usar 0.0.0.0 para que sea accesible
# desde fuera del contenedor (a través del puerto 8501).
CMD ["streamlit", "run", "app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]