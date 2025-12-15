from typing import Dict


# -------------------- BMI --------------------
def calculate_bmi(weight: float, height: float) -> float:
    height_m = height / 100 if height > 3 else height
    return round(weight / (height_m ** 2), 2)


def bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    elif bmi < 30:
        return "overweight"
    else:
        return "obese"


# -------------------- BMR (Mifflin–St Jeor) --------------------
def calculate_bmr(weight: float, height: float, age: int, gender: str) -> float:
    height_cm = height if height > 3 else height * 100
    gender = gender.lower()

    if gender == "male":
        return 10 * weight + 6.25 * height_cm - 5 * age + 5
    else:
        return 10 * weight + 6.25 * height_cm - 5 * age - 161


# -------------------- Activity Multiplier --------------------
def activity_multiplier(level: str) -> float:
    levels = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very_active": 1.9,
    }
    return levels.get(level.lower(), 1.2)


# -------------------- TDEE --------------------
def calculate_tdee(weight, height, age, gender, activity_level) -> float:
    bmr = calculate_bmr(weight, height, age, gender)
    return round(bmr * activity_multiplier(activity_level), 2)


# -------------------- Calories (BMI + TDEE + Goal) --------------------
def calories_from_tdee_and_bmi(tdee: float, bmi: float, goal: str) -> float:
    goal = goal.lower()

    if goal in ["loss", "weight_loss"]:
        if bmi >= 30:
            factor = 0.75
        elif bmi >= 25:
            factor = 0.80
        else:
            factor = 0.85

    elif goal in ["gain", "muscle_gain"]:
        if bmi < 18.5:
            factor = 1.20
        else:
            factor = 1.10

    else:  
        factor = 1.0

    return round(tdee * factor, 2)


# -------------------- Protein (BMI + Goal) --------------------
def protein_from_bmi(weight: float, bmi: float, goal: str) -> float:
    goal = goal.lower()

    if goal in ["loss", "weight_loss"]:
        if bmi >= 30:
            protein = weight * 2.3
        elif bmi >= 25:
            protein = weight * 2.1
        else:
            protein = weight * 1.8

    elif goal in ["gain", "muscle_gain"]:
        protein = weight * 2.2

    else: 
        protein = weight * 1.6

    return round(protein, 2)


# -------------------- Final Summary --------------------
def get_fitness_summary(
    weight: float,
    height: float,
    age: int,
    gender: str,
    activity_level: str,
    goal: str
) -> Dict[str, float]:

    bmi = calculate_bmi(weight, height)
    tdee = calculate_tdee(weight, height, age, gender, activity_level)

    calories = calories_from_tdee_and_bmi(tdee, bmi, goal)
    protein = protein_from_bmi(weight, bmi, goal)

    return {
        "BMI": bmi,
        "BMI_Category": bmi_category(bmi),
        "TDEE_kcal": tdee,
        "Target_Calories_kcal": calories,
        "Protein_g_per_day": protein
    }


