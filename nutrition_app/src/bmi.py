"""
BMI Calculation Module

This module calculates Body Mass Index (BMI) and categorizes it.
"""


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """
    Calculate BMI from weight and height.
    
    Formula: BMI = weight (kg) / (height (m))^2
    
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
    
    Returns:
        BMI value (float)
    """
    height_m = height_cm / 100.0
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)


def categorize_bmi(bmi: float) -> tuple[str, str]:
    """
    Categorize BMI into health categories.
    
    Categories:
    - Underweight: BMI < 18.5
    - Normal: 18.5 <= BMI < 25
    - Overweight: 25 <= BMI < 30
    - Obese: BMI >= 30
    
    Args:
        bmi: BMI value
    
    Returns:
        Tuple of (category_name, description)
    """
    if bmi < 18.5:
        return "Underweight", "You may need to gain weight. Consult a healthcare provider."
    elif bmi < 25:
        return "Normal", "Your weight is within a healthy range."
    elif bmi < 30:
        return "Overweight", "Consider a balanced diet and regular exercise."
    else:
        return "Obese", "Consult a healthcare provider for a personalized plan."


def get_bmi_info(weight_kg: float, height_cm: float) -> dict:
    """
    Get complete BMI information including value and category.
    
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
    
    Returns:
        Dictionary with BMI value, category, and description
    """
    bmi = calculate_bmi(weight_kg, height_cm)
    category, description = categorize_bmi(bmi)
    
    return {
        "bmi": bmi,
        "category": category,
        "description": description
    }
