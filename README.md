# Language Detection App

A web app that detects the language of input text using a custom-trained ML model. Built with a FastAPI backend and a plain HTML/CSS/JS frontend.

## Project Structure

```
Project/
├── backend/
│   ├── main.py            # FastAPI app
│   ├── train_model.py     # Train and save the ML model
│   ├── requirements.txt   # Python dependencies
│   ├── language_model.pkl # Trained model (generated)
│   └── vectorizer.pkl     # Fitted vectorizer (generated)
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
└── Language Detection.ipynb
```

## Setup

### Backend

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```

3. Train the model (required before running the API):
   ```bash
   python backend/train_model.py
   ```

4. Start the API server:
   ```bash
   python backend/main.py
   ```
   The API will be available at `http://localhost:8000`.

### Frontend

Open `frontend/index.html` in your browser. Make sure the backend is running first.

## API

`POST /detect-language`

```json
{ "text": "Hello, how are you?" }
```

Response:
```json
{
  "language_code": "en",
  "language_name": "English",
  "confidence": "high",
  "probability": 0.98
}
```

## Supported Languages

English, Spanish, French, German, Chinese, Japanese, Korean, Arabic, Russian, Portuguese, Italian, Dutch, Turkish, Hindi, Thai, Swedish, Persian, Urdu, Indonesian, Tamil, Estonian, Romanian, Latin, Pushto.

## Notes

- `.pkl` model files are excluded from version control. Run `train_model.py` to regenerate them.
- The model requires at least 10 characters of input for accurate detection.
