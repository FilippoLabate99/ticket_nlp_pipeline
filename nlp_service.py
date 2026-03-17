# La logica di Machine Learning (HuggingFace + spaCy)

import spacy
from transformers import pipeline

class NLPProcessor:
    def __init__(self):
        print("Caricamento modelli NLP in corso... (potrebbe richiedere qualche secondo)")
        
        # Carico il modello spaCy per la Named Entity Recognition (NER)
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            raise RuntimeError("Modello spaCy non trovato. Esegui: python -m spacy download en_core_web_sm")

        # Pipeline HuggingFace per il Sentiment Analysis
        self.sentiment_analyzer = pipeline(
            "sentiment-analysis", 
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )

        # Pipeline HuggingFace per la Zero-Shot Classification (categorizzazione senza training)
        self.classifier = pipeline(
            "zero-shot-classification", 
            model="facebook/bart-large-mnli"
        )
        
        # Categorie in cui voglio smistare i ticket
        self.categories = [
            "Billing and Payments", 
            "Technical Support", 
            "Refund Request", 
            "Shipping and Delivery",
            "General Inquiry"
        ]
        print("Modelli caricati con successo!")

    def extract_entities(self, text: str):
        doc = self.nlp(text)
        entities = [{"text": ent.text, "label": ent.label_} for ent in doc.ents]
        return entities

    def analyze_ticket(self, text: str):
        # Eseguo NER
        entities = self.extract_entities(text)
        
        # Analisi Sentiment
        sentiment_result = self.sentiment_analyzer(text)[0]
        
        # Categorizzazione Zero-Shot
        classification = self.classifier(text, candidate_labels=self.categories)
        top_category = classification['labels'][0]
        top_score = classification['scores'][0]

        return {
            "sentiment": sentiment_result['label'],
            "sentiment_score": round(sentiment_result['score'], 4),
            "category": top_category,
            "category_score": round(top_score, 4),
            "entities": entities
        }