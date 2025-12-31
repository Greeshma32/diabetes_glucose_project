import os
import numpy as np
import joblib
from tensorflow.keras.models import load_model

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model")

model = load_model(
    os.path.join(MODEL_DIR, "lstm_glucose_model.h5"),
    compile=False
)
scaler_X = joblib.load(os.path.join(MODEL_DIR, "scaler_X.pkl"))
scaler_y = joblib.load(os.path.join(MODEL_DIR, "scaler_y.pkl"))

# Sample meal input (example)
current_glucose = 180
carbs = 90
protein = 18
fat = 6
insulin = 3

X = np.array([[current_glucose, carbs, protein, fat, insulin]])
X_scaled = scaler_X.transform(X)
X_scaled = X_scaled.reshape((1, 1, 5))

prediction_scaled = model.predict(X_scaled)
prediction = scaler_y.inverse_transform(prediction_scaled)

print("Predicted Glucose Levels:")
print("30 min:", round(prediction[0][0], 1), "mg/dL")
print("60 min:", round(prediction[0][1], 1), "mg/dL")
print("120 min:", round(prediction[0][2], 1), "mg/dL")
