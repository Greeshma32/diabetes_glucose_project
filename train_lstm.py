import os
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import joblib

# ✅ Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ✅ Correct data path
DATA_PATH = os.path.join(BASE_DIR, "data", "glucose_lstm_data.csv")
MODEL_DIR = os.path.join(BASE_DIR, "model")

os.makedirs(MODEL_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

X = df[["current_glucose", "carbs_g", "protein_g", "fat_g", "insulin_units"]]
y = df[["glucose_30", "glucose_60", "glucose_120"]]

scaler_X = MinMaxScaler()
scaler_y = MinMaxScaler()

X_scaled = scaler_X.fit_transform(X)
y_scaled = scaler_y.fit_transform(y)

X_scaled = X_scaled.reshape((X_scaled.shape[0], 1, X_scaled.shape[1]))

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y_scaled, test_size=0.2, random_state=42
)

model = Sequential([
    LSTM(64, input_shape=(1, X_scaled.shape[2])),
    Dense(32, activation="relu"),
    Dense(3)
])

model.compile(optimizer="adam", loss="mse", metrics=["mae"])

model.fit(
    X_train,
    y_train,
    epochs=30,
    batch_size=32,
    validation_split=0.1
)

model.save(os.path.join(MODEL_DIR, "lstm_glucose_model.h5"))
joblib.dump(scaler_X, os.path.join(MODEL_DIR, "scaler_X.pkl"))
joblib.dump(scaler_y, os.path.join(MODEL_DIR, "scaler_y.pkl"))

print("✅ Model and scalers saved inside /model folder")
