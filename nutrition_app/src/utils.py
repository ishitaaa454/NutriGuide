"""
Utility Functions Module

Helper functions for the nutrition recommendation system.
"""


def validate_inputs(age: int, weight_kg: float, height_cm: float) -> tuple[bool, str]:
    """
    Validate user inputs for reasonable values.
    
    Args:
        age: Age in years
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if age < 1 or age > 120:
        return False, "Age must be between 1 and 120 years."
    
    if weight_kg < 10 or weight_kg > 300:
        return False, "Weight must be between 10 and 300 kg."
    
    if height_cm < 50 or height_cm > 250:
        return False, "Height must be between 50 and 250 cm."
    
    return True, ""


def format_meal_plan(meal_plan: dict) -> str:
    """
    Format meal plan dictionary into readable string.
    
    Args:
        meal_plan: Dictionary with meal categories and items
    
    Returns:
        Formatted string
    """
    formatted = []
    for meal_type, items in meal_plan.items():
        if items:
            formatted.append(f"{meal_type.capitalize()}: {', '.join(items)}")
    return "\n".join(formatted)
