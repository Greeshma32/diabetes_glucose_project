import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOOD_FILE = os.path.join(BASE_DIR, "data", "indian_foods.csv")

df_food = pd.read_csv(FOOD_FILE)

# Normalize dataset once
df_food["food_name"] = df_food["food_name"].str.strip()
df_food["portion"] = df_food["portion"].str.strip()

# -------------------------------
# VALID PORTIONS PER FOOD
# -------------------------------
FOOD_PORTION_RULES = {
    # Rice
    "Rice (White)": ["Small bowl", "Medium bowl", "Large bowl"],
    "Brown Rice": ["Small bowl", "Medium bowl", "Large bowl"],
    "Jeera Rice": ["Medium bowl"],
    "Lemon Rice": ["Medium bowl"],
    "Curd Rice": ["Medium bowl"],
    "Pulihora": ["Medium bowl"],
    "Veg Biryani": ["Medium bowl"],
    "Chicken Biryani": ["Medium bowl"],

    # Rotis
    "Chapati": ["1 piece", "2 pieces"],
    "Phulka": ["1 piece", "2 pieces"],
    "Paratha": ["1 piece"],
    "Aloo Paratha": ["1 piece"],
    "Naan": ["1 piece"],
    "Poori": ["1 piece"],

    # Dal
    "Dal (Toor)": ["1 katori"],
    "Dal (Moong)": ["1 katori"],
    "Dal (Masoor)": ["1 katori"],
    "Rajma": ["1 katori"],
    "Chole": ["1 katori"],
    "Sambar": ["1 bowl"],

    # Curries
    "Chicken Curry": ["1 bowl"],
    "Chicken Fry": ["1 bowl"],
    "Fish Curry": ["1 bowl"],
    "Egg Curry": ["1 bowl"],
    "Paneer Curry": ["1 bowl"],
    "Mixed Veg Curry": ["1 bowl"],
    "Aloo Curry": ["1 bowl"],
    "Bhindi Fry": ["1 bowl"],

    # Breakfast
    "Idli": ["1 piece", "2 pieces"],
    "Dosa": ["1 piece"],
    "Masala Dosa": ["1 piece"],
    "Upma": ["1 bowl"],
    "Uttapam": ["1 piece"],
    "Pesarattu": ["1 piece"],

    # Dairy
    "Milk (Toned)": ["1 cup"],
    "Curd": ["1 cup"],
    "Buttermilk": ["1 cup"],

    # Fruits
    "Banana": ["1 medium"],
    "Apple": ["1 medium"],
    "Mango": ["1 cup"],
    "Orange": ["1 medium"],
    "Papaya": ["1 cup"],
}


def get_food_nutrition(food_name, portion):
    row = df_food[
        (df_food["food_name"] == food_name) &
        (df_food["portion"] == portion)
    ]

    if row.empty:
        return None

    return {
        "carbs": float(row.iloc[0]["carbs_g"]),
        "protein": float(row.iloc[0]["protein_g"]),
        "fat": float(row.iloc[0]["fat_g"]),
    }
