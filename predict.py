import os
import numpy as np
import joblib
from tensorflow.keras.models import load_model

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model")

# Load model and scalers (IMPORTANT: compile=False)
model = load_model(
    os.path.join(MODEL_DIR, "lstm_glucose_model.h5"),
    compile=False
)
scaler_X = joblib.load(os.path.join(MODEL_DIR, "scaler_X.pkl"))
scaler_y = joblib.load(os.path.join(MODEL_DIR, "scaler_y.pkl"))

def predict_glucose(current, carbs, protein, fat, insulin):
    """
    Predict post-meal glucose at 30, 60, and 120 minutes
    """

    X = np.array([[current, carbs, protein, fat, insulin]])
    X_scaled = scaler_X.transform(X)
    X_scaled = X_scaled.reshape((1, 1, 5))

    prediction_scaled = model.predict(X_scaled)
    prediction = scaler_y.inverse_transform(prediction_scaled)

    return {
        "30_min": round(float(prediction[0][0]), 1),
        "60_min": round(float(prediction[0][1]), 1),
        "120_min": round(float(prediction[0][2]), 1),
    }
