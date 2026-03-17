import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
import pickle

# Load data
print("Loading data...")
data = pd.read_csv("language.csv")

print(f"Dataset shape: {data.shape}")
print(f"Languages: {data['language'].unique()}")

# Prepare features and labels
x = np.array(data['Text'])
y = np.array(data['language'])

# Create CountVectorizer with character n-grams for better CJK detection
print("\nVectorizing text...")
cv = CountVectorizer(
    analyzer='char',  # Use character-level analysis (better for CJK)
    ngram_range=(1, 3),  # Use 1-3 character n-grams
    max_features=50000  # Limit features to prevent overfitting
)
X = cv.fit_transform(x)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)

# Train model
print("\nTraining Multinomial Naive Bayes model...")
model = MultinomialNB()
model.fit(X_train, y_train)

# Evaluate
accuracy = model.score(X_test, y_test)
print(f"\nModel accuracy: {accuracy * 100:.2f}%")

# Save model and vectorizer
print("\nSaving model and vectorizer...")
with open('language_model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('vectorizer.pkl', 'wb') as f:
    pickle.dump(cv, f)

print("\n✓ Model and vectorizer saved successfully!")
print("  - language_model.pkl")
print("  - vectorizer.pkl")
