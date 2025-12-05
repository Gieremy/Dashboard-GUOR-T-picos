# Dockerfile (en la raíz del proyecto)
# Utilizado para construir el servicio ETL

FROM python:3.11-slim

# 1. Directorio de trabajo
WORKDIR /app

# 2. Copiar e instalar las dependencias
# Es CRÍTICO que requirements.txt esté en el mismo nivel que este Dockerfile
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 3. Copiar el resto del código (scripts/ y demás)
# Esto garantiza que el comando 'python scripts/scheduler.py' funcione
COPY . .

# Este contenedor no necesita un comando CMD fijo, ya que lo define
# el docker-compose.yml con 'command: python scripts/scheduler.py'