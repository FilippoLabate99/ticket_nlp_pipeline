# Il file principale che avvia l'API FastAPI

from fastapi import FastAPI, HTTPException
from schemas import TicketRequest, TicketResponse
from nlp_service import NLPProcessor

app = FastAPI(
    title="Customer Support NLP Pipeline",
    description="API per la classificazione e analisi dei ticket di supporto clienti.",
    version="1.0.0"
)

# Inizializziamo il processore NLP (variabile globale per tenerlo in memoria)
nlp_processor = None

@app.on_event("startup")
async def startup_event():
    global nlp_processor
    # Il modello viene caricato all'avvio del server
    nlp_processor = NLPProcessor()

@app.post("/api/v1/analyze-ticket", response_model=TicketResponse)
async def analyze_ticket_endpoint(ticket: TicketRequest):
    if not ticket.text.strip():
        raise HTTPException(status_code=400, detail="Il testo del ticket non può essere vuoto.")
    
    try:
        # Passiamo il testo al nostro servizio ML
        analysis_result = nlp_processor.analyze_ticket(ticket.text)
        
        # Costruiamo e restituiamo la risposta
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            sentiment=analysis_result["sentiment"],
            sentiment_score=analysis_result["sentiment_score"],
            category=analysis_result["category"],
            category_score=analysis_result["category_score"],
            entities=analysis_result["entities"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Errore interno del server: {str(e)}")