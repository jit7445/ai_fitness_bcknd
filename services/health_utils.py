# =========================
# health_utils.py
# =========================

def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate Body Mass Index (BMI).
    If height is provided in centimeters, convert to meters.
    Formula: BMI = weight (kg) / height (m)^2
    """
    # Auto-convert if height > 3 (assuming height in cm)
    height_m = height / 100 if height > 3 else height
    return round(weight / (height_m ** 2), 2)


def calculate_bmr(weight: float, height: float, age: int, gender: str) -> float:
    """
    Calculate Basal Metabolic Rate (BMR) using the Mifflin-St Jeor Equation.
    Height can be in cm or meters (auto-detected).
    """
    height_cm = height if height > 3 else height * 100
    if gender.lower() == "male":
        return 10 * weight + 6.25 * height_cm - 5 * age + 5
    else:
        return 10 * weight + 6.25 * height_cm - 5 * age - 161


def activity_multiplier(level: str) -> float:
    """
    Return multiplier based on activity level.
    """
    levels = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very_active": 1.9,
    }
    return levels.get(level.lower(), 1.2)


def calculate_tdee(weight: float, height: float, age: int, gender: str, activity_level: str) -> float:
    """
    Calculate Total Daily Energy Expenditure (TDEE).
    """
    bmr = calculate_bmr(weight, height, age, gender)
    return round(bmr * activity_multiplier(activity_level), 2)


def protein_and_calories(weight: float, goal: str):
    """
    Suggest protein intake (grams/day) and calorie adjustment factor based on goal.
    """
    goal = goal.lower()
    if goal == "maintain":
        protein = weight * 1.6
        factor = 1.0
    elif goal in ["loss", "weight_loss"]:
        protein = weight * 2.0
        factor = 0.8  # 20% deficit
    elif goal in ["gain", "muscle_gain"]:
        protein = weight * 2.2
        factor = 1.15  # 15% surplus
    else:
        protein = weight * 1.6
        factor = 1.0
    return round(protein, 2), factor


def get_fitness_summary(weight: float, height: float, age: int, gender: str, activity_level: str, goal: str):
    """
    Return BMI, TDEE, adjusted calories, and recommended protein intake.
    Useful as a reusable utility in API routes or other modules.
    """
    bmi = calculate_bmi(weight, height)
    tdee = calculate_tdee(weight, height, age, gender, activity_level)
    protein, cal_factor = protein_and_calories(weight, goal)
    adjusted_calories = round(tdee * cal_factor, 2)

    return {
        "BMI": bmi,
        "TDEE": tdee,
        "AdjustedCalories": adjusted_calories,
        "ProteinIntake_g_per_day": protein,
    }
