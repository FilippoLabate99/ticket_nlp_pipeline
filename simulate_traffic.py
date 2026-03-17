import requests
import random
import csv
import time

# Configurazione
API_URL = "http://127.0.0.1:8000/api/v1/analyze-ticket"
NUM_TICKETS = 20  #100
OUTPUT_FILE = "ticket_analysis_results.csv"

templates = [
    "I am very angry! My order #{order_id} arrived completely broken. I want a refund now, or I will call my lawyer {name}.",
    "Hello, I can't log into my account. It keeps giving me error 500. Can technical support help me? Thanks, {name}.",
    "Where is my package? The tracking says delivered yesterday but I haven't received anything from Amazon.",
    "I was charged twice for invoice {invoice_id} on my credit card. Please fix this billing issue immediately.",
    "Hi, I would like to know what your return policy is. Can I return a product after 30 days? Best, {name}.",
    "My laptop screen is flickering constantly. This is unacceptable for a brand new device from Apple!",
    "Thank you so much! Your customer service was amazing and my issue with order #{order_id} is resolved."
]

names = ["John Doe", "Jane Smith", "Mario Rossi", "Elon Musk", "Tim Cook"]

print(f"Inizio generazione e analisi di {NUM_TICKETS} ticket fittizi...")
start_time = time.time()
results = []

for i in range(1, NUM_TICKETS + 1):
    # 1. Genera un ticket fittizio mescolando i dati
    ticket_id = f"TCK-{random.randint(10000, 99999)}"
    text = random.choice(templates).format(
        order_id=random.randint(100, 999),
        invoice_id=random.randint(1000, 9999),
        name=random.choice(names)
    )
    
    payload = {"ticket_id": ticket_id, "text": text}
    
    # 2. Invia la richiesta all'API
    try:
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()  # Solleva un'eccezione se c'è un errore HTTP
        data = response.json()
        
        # 3. Salva i risultati estratti
        results.append({
            "Ticket ID": data["ticket_id"],
            "Testo Originale": text,
            "Categoria": data["category"],
            "Confidenza Categoria": data["category_score"],
            "Sentiment": data["sentiment"],
            "Entità Trovate": ", ".join([e["text"] for e in data["entities"]]) if data["entities"] else "Nessuna"
        })
        print(f"[{i}/{NUM_TICKETS}] Ticket {ticket_id} analizzato: {data['category']} ({data['sentiment']})")
        
    except requests.exceptions.RequestException as e:
        print(f"Errore di connessione all'API per il ticket {ticket_id}: {e}")
        break

# 4. Esporta i risultati in un file CSV
if results:
    with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    
    end_time = time.time()
    print(f"\nOperazione completata in {round(end_time - start_time, 2)} secondi!")
    print(f"I risultati sono stati salvati nel file: {OUTPUT_FILE}")