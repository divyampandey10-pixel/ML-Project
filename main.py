from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pickle
import numpy as np

# Load the trained model and vectorizer
print("Loading trained model...")
with open('backend/language_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('backend/vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

print("✓ Model loaded successfully!")

app = FastAPI(title="Language Detection API - Custom Trained Model")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str

class LanguageResponse(BaseModel):
    language_code: str
    language_name: str
    confidence: str
    probability: float

@app.get("/")
async def root():
    return {"message": "Language Detection API is running"}

@app.post("/detect-language", response_model=LanguageResponse)
async def detect_language(input_data: TextInput):
    try:
        text = input_data.text.strip()
        
        if not text:
            raise HTTPException(
                status_code=400,
                detail="Text cannot be empty."
            )
        
        if len(text) < 10:
            raise HTTPException(
                status_code=400,
                detail="Text is too short for accurate detection. Please provide at least 10 characters or a few words."
            )
        
        # Transform text using the trained vectorizer
        text_vectorized = vectorizer.transform([text])
        
        # Predict language
        predicted_language = model.predict(text_vectorized)[0]
        
        # Get prediction probabilities
        probabilities = model.predict_proba(text_vectorized)[0]
        max_probability = np.max(probabilities)
        
        # Language code mapping (simplified - using first 2 letters lowercase)
        lang_code_map = {
            'English': 'en', 'Spanish': 'es', 'French': 'fr', 'German': 'de',
            'Chinese': 'zh', 'Japanese': 'ja', 'Korean': 'ko', 'Arabic': 'ar',
            'Russian': 'ru', 'Portuguese': 'pt', 'Portugese': 'pt', 'Italian': 'it',
            'Dutch': 'nl', 'Turkish': 'tr', 'Hindi': 'hi', 'Thai': 'th',
            'Swedish': 'sv', 'Persian': 'fa', 'Urdu': 'ur', 'Indonesian': 'id',
            'Tamil': 'ta', 'Estonian': 'et', 'Romanian': 'ro', 'Latin': 'la',
            'Pushto': 'ps'
        }
        
        lang_code = lang_code_map.get(predicted_language, predicted_language[:2].lower())
        
        # Determine confidence level
        if max_probability >= 0.9:
            confidence = "high"
        elif max_probability >= 0.7:
            confidence = "medium"
        else:
            confidence = "low"
        
        return LanguageResponse(
            language_code=lang_code,
            language_name=predicted_language,
            confidence=confidence,
            probability=round(float(max_probability), 3)
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
