# Immagine leggera con Python 3.11 (massima compatibilità con i wheel di Piper)
FROM python:3.11-slim

# ffmpeg serve per produrre l'MP3 finale
RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ /app/

# Cartelle per i modelli (cache) e gli output, sovrascrivibili da compose
ENV MODELS_DIR=/models \
    OUTPUT_DIR=/output
RUN mkdir -p /models /output

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
