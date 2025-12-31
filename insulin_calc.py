def calculate_insulin(carbs, current_glucose, target_glucose, icr, isf):
    """
    Calculate insulin using doctor-prescribed rules
    """

    meal_insulin = carbs / icr
    correction_insulin = max(0, (current_glucose - target_glucose) / isf)

    total_insulin = meal_insulin + correction_insulin
    return round(total_insulin, 1)
