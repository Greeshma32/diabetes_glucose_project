from flask import Flask, render_template, request
from predict import predict_glucose
from insulin_calc import calculate_insulin
from food_utils import get_food_nutrition, FOOD_PORTION_RULES

app = Flask(__name__)

# -------------------------------
# ADJUSTMENT FACTORS
# -------------------------------
BODY_TYPE_FACTOR = {
    "Lean": 0.9,
    "Normal": 1.0,
    "Overweight": 1.1
}

EXERCISE_TIMING_FACTOR = {
    "None": 1.0,
    "Before": 0.85,
    "After": 0.9
}

PREGNANCY_FACTOR = {
    "No": 1.0,
    "Yes": 1.2
}


def get_body_type(weight, height):
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        return "Lean"
    elif bmi < 25:
        return "Normal"
    else:
        return "Overweight"


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        current = float(request.form["current"])
        food = request.form["food"]
        portion = request.form["portion"]

        icr = float(request.form["icr"])
        isf = float(request.form["isf"])
        target = float(request.form["target"])

        height_cm = float(request.form["height"])
        height = height_cm / 100
        weight = float(request.form["weight"])

        exercise = request.form["exercise"]
        pregnancy = request.form["pregnancy"]

        valid_portions = FOOD_PORTION_RULES.get(food, [])
        if portion not in valid_portions:
            return render_template(
                "input.html",
                error=f"For {food}, select portion: {', '.join(valid_portions)}"
            )

        nutrition = get_food_nutrition(food, portion)
        if nutrition is None:
            return render_template(
                "input.html",
                error="Food and portion combination not found."
            )

        carbs = nutrition["carbs"]
        protein = nutrition["protein"]
        fat = nutrition["fat"]

        insulin = calculate_insulin(carbs, current, target, icr, isf)

        body_type = get_body_type(weight, height)
        insulin *= BODY_TYPE_FACTOR[body_type]

        insulin *= PREGNANCY_FACTOR[pregnancy]
        insulin *= EXERCISE_TIMING_FACTOR[exercise]

        insulin = max(round(insulin, 1), 1.0)

        glucose = predict_glucose(current, carbs, protein, fat, insulin)

        return render_template(
            "result.html",
            food=food,
            portion=portion,
            insulin=insulin,
            glucose=glucose,
            body_type=body_type,
            exercise=exercise,
            pregnancy=pregnancy
        )

    return render_template("input.html")


if __name__ == "__main__":
    app.run(debug=True)