# I modelli Pydantic per validare i dati in entrata/uscita

from pydantic import BaseModel, Field
from typing import List, Dict

class TicketRequest(BaseModel):
    ticket_id: str = Field(..., description="L'ID univoco del ticket")
    text: str = Field(..., description="Il contenuto del messaggio del cliente")

class TicketResponse(BaseModel):
    ticket_id: str
    sentiment: str
    sentiment_score: float
    category: str
    category_score: float
    entities: List[Dict[str, str]]