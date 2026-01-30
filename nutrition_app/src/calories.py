"""
Calorie Calculation Module

This module calculates Basal Metabolic Rate (BMR) and daily calorie requirements
based on user's age, gender, weight, height, and activity level.
"""


def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> float:
    """
    Calculate Basal Metabolic Rate (BMR) using Mifflin-St Jeor Equation.
    
    Formula:
    - Men: BMR = 10 * weight(kg) + 6.25 * height(cm) - 5 * age + 5
    - Women: BMR = 10 * weight(kg) + 6.25 * height(cm) - 5 * age - 161
    
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
        age: Age in years
        gender: "Male" or "Female"
    
    Returns:
        BMR in calories per day
    """
    base_bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age
    
    if gender.lower() in ["male", "m"]:
        bmr = base_bmr + 5
    else:  # Female
        bmr = base_bmr - 161
    
    return round(bmr, 2)


def get_activity_multiplier(activity_level: str) -> float:
    """
    Get activity multiplier for Total Daily Energy Expenditure (TDEE).
    
    Activity Multipliers:
    - Sedentary: 1.2 (little or no exercise)
    - Lightly Active: 1.375 (light exercise 1-3 days/week)
    - Moderately Active: 1.55 (moderate exercise 3-5 days/week)
    - Very Active: 1.725 (hard exercise 6-7 days/week)
    
    Args:
        activity_level: Activity level string
    
    Returns:
        Activity multiplier (float)
    """
    activity_map = {
        "sedentary": 1.2,
        "lightly active": 1.375,
        "moderately active": 1.55,
        "very active": 1.725
    }
    
    return activity_map.get(activity_level.lower(), 1.2)


def calculate_tdee(weight_kg: float, height_cm: float, age: int, 
                   gender: str, activity_level: str) -> float:
    """
    Calculate Total Daily Energy Expenditure (TDEE).
    
    Formula: TDEE = BMR * Activity Multiplier
    
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
        age: Age in years
        gender: "Male" or "Female"
        activity_level: Activity level string
    
    Returns:
        TDEE in calories per day
    """
    bmr = calculate_bmr(weight_kg, height_cm, age, gender)
    multiplier = get_activity_multiplier(activity_level)
    tdee = bmr * multiplier
    return round(tdee, 2)


def adjust_calories_for_goal(tdee: float, goal: str) -> float:
    """
    Adjust daily calorie requirement based on weight goal.
    
    Adjustments:
    - Lose weight: -500 kcal (deficit for ~0.5 kg/week loss)
    - Maintain weight: No change
    - Gain weight: +300 kcal (surplus for gradual gain)
    
    Args:
        tdee: Total Daily Energy Expenditure
        goal: Weight goal ("Lose weight", "Maintain weight", "Gain weight")
    
    Returns:
        Adjusted calorie requirement
    """
    goal_lower = goal.lower()
    
    if "lose" in goal_lower:
        adjusted = tdee - 500
    elif "gain" in goal_lower:
        adjusted = tdee + 300
    else:  # Maintain weight
        adjusted = tdee
    
    # Ensure minimum safe calorie intake (1200 for women, 1500 for men)
    adjusted = max(adjusted, 1200)
    
    return round(adjusted, 2)


def get_calorie_requirement(weight_kg: float, height_cm: float, age: int,
                           gender: str, activity_level: str, goal: str) -> dict:
    """
    Get complete calorie requirement information.
    
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
        age: Age in years
        gender: "Male" or "Female"
        activity_level: Activity level string
        goal: Weight goal
    
    Returns:
        Dictionary with BMR, TDEE, and adjusted calories
    """
    bmr = calculate_bmr(weight_kg, height_cm, age, gender)
    tdee = calculate_tdee(weight_kg, height_cm, age, gender, activity_level)
    adjusted_calories = adjust_calories_for_goal(tdee, goal)
    
    return {
        "bmr": bmr,
        "tdee": tdee,
        "adjusted_calories": adjusted_calories,
        "goal": goal
    }
