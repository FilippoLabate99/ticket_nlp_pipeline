# 🎫 Customer Support NLP Pipeline

![Python](https://img.shields.io/badge/Python-3.10-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688.svg)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Transformers-F9AB00.svg)
![spaCy](https://img.shields.io/badge/spaCy-3.7.2-09A3D5.svg)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg)

## 📌 Overview
This project is a complete, production-ready Machine Learning REST API designed to automate the triage of customer support tickets. 

Customer care teams often face bottlenecks when manually categorizing thousands of daily emails. This microservice ingests ticket texts and uses advanced Natural Language Processing (NLP) to automatically extract actionable insights, reducing response times and improving prioritization.

### ✨ Key Features
1. **Zero-Shot Classification:** Categorizes tickets into predefined business categories (e.g., *Refund Request, Technical Support*) without requiring a custom-trained dataset, utilizing HuggingFace's `BART` model.
2. **Sentiment Analysis:** Detects the emotional tone of the customer (Positive, Negative, Neutral) using a distilled `BERT` model, allowing teams to prioritize angry customers.
3. **Named Entity Recognition (NER):** Extracts key entities such as order numbers, dates, organizations, and names using `spaCy`.
4. **Traffic Simulation:** Includes a built-in Python script to generate synthetic tickets, stress-test the API, and export the analysis to a CSV file.

## 🏗 Tech Stack
* **API Framework:** FastAPI (with Uvicorn)
* **NLP & Machine Learning:** HuggingFace `transformers`, `spaCy`, `PyTorch`
* **Data Validation:** Pydantic
* **Containerization:** Docker

---

## 🚀 Getting Started

You can run this project either locally using a Python virtual environment or inside a Docker container.

### Option A: Local Installation

1. **Clone the repository and create a virtual environment:**
   ```bash
   git clone https://github.com/FilippoLabate99/ticket_nlp_pipeline.git
   cd ticket_nlp_pipeline
   python3 -m venv your_env_name
   source your_env_name/bin/activate
   ```

2. **Install dependencies and download the spaCy model:**
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

3. **Start the API server:**
   ```bash
   uvicorn main:app --reload
   ```
   *The API will be available at `http://127.0.0.1:8000`. You can view the interactive Swagger documentation at `http://127.0.0.1:8000/docs`.*

### Option B: Docker (Recommended)

1. **Build the Docker image:**
   ```bash
   docker build -t ticket-nlp-api .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8000:8000 ticket-nlp-api
   ```

---

## 🧪 Usage & Testing

### 1. Test via Swagger UI
Navigate to `http://127.0.0.1:8000/docs` in your browser. Open the `POST /api/v1/analyze-ticket` endpoint and test it with a JSON payload:

```json
{
  "ticket_id": "TCK-12345",
  "text": "I am extremely angry! My order #9988 from Apple arrived completely broken yesterday. I want a refund immediately."
}
```

### 2. Run the Traffic Simulator
To simulate a real-world scenario with continuous incoming tickets, open a new terminal, activate your virtual environment, and run the simulation script:

```bash
python simulate_traffic.py
```
This script will generate synthetic tickets, send them to the API, and save the NLP analysis results into a `ticket_analysis_results.csv` file.

---

## 📁 Project Structure

```text
ticket_nlp_pipeline/
├── main.py                # FastAPI application instance and endpoints
├── nlp_service.py         # NLP Engine (HuggingFace + spaCy integration)
├── schemas.py             # Pydantic models for request/response validation
├── simulate_traffic.py    # Synthetic data generation and API testing script
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker image configuration
└── .dockerignore          # Files to exclude from the Docker build
```

## 👨‍💻 Author
**[Filippo Labate]**
* Data Science and Engineering Graduate (AI Curriculum)
* [LinkedIn Profile](https://www.linkedin.com/in/filippo-labate-83b88332a/)