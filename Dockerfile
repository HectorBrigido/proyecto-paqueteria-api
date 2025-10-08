# Usar una imagen base oficial de Python
FROM python:3.11-slim

# Establecer variables de entorno para evitar que Python genere archivos .pyc y para que los logs se muestren inmediatamente
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Establecer el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar el archivo de requerimientos e instalar las dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo el código del proyecto al directorio de trabajo
COPY . .

# Exponer el puerto 8000 para que la aplicación sea accesible desde fuera del contenedor
EXPOSE 8000