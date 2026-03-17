# Immagine ufficiale di Python leggera come base
FROM python:3.10-slim

# Directory di lavoro all'interno del container
WORKDIR /app

# Aggiornamento pacchetti di sistema e installazione build-essential 
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copia di solo il file delle dipendenze 
COPY requirements.txt .

# Installazione delle librerie Python
RUN pip install --no-cache-dir -r requirements.txt

# Download del modello linguistico di spaCy direttamente in fase di build
RUN python -m spacy download en_core_web_sm

# Copia del resto del codice sorgente nell'immagine
COPY . .

# Esposizione della porta su cui girerà FastAPI
EXPOSE 8000

# Comando per avviare l'API. 
# Nota: uso "0.0.0.0" per rendere il server accessibile dall'esterno del container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]