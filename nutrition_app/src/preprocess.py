"""
Data Preprocessing Module

This module handles loading and preprocessing food data.
"""

import pandas as pd
import json
import os


def load_food_dataset(file_path: str = None) -> pd.DataFrame:
    """
    Load food dataset from CSV file.
    
    Args:
        file_path: Path to food dataset CSV. If None, uses default path.
    
    Returns:
        DataFrame with food data
    """
    if file_path is None:
        # Get the directory of this file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.normpath(os.path.join(current_dir, "..", "data", "food_dataset.csv"))
    
    df = pd.read_csv(file_path)
    return df


def load_diet_rules(file_path: str = None) -> dict:
    """
    Load diet rules from JSON file.
    
    Args:
        file_path: Path to diet rules JSON. If None, uses default path.
    
    Returns:
        Dictionary with diet rules
    """
    if file_path is None:
        # Get the directory of this file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.normpath(os.path.join(current_dir, "..", "models", "diet_rules.json"))
    
    with open(file_path, 'r', encoding='utf-8') as f:
        rules = json.load(f)
    
    return rules


def filter_foods_by_preference(df: pd.DataFrame, dietary_preference: str) -> pd.DataFrame:
    """
    Filter foods based on dietary preference.
    
    Args:
        df: Food dataset DataFrame
        dietary_preference: "Vegetarian", "Non-vegetarian", or "Vegan"
    
    Returns:
        Filtered DataFrame
    """
    if dietary_preference.lower() == "vegetarian":
        return df[df['dietary_preference'].isin(['Vegetarian', 'Vegan'])]
    elif dietary_preference.lower() == "non-vegetarian":
        return df
    elif dietary_preference.lower() == "vegan":
        return df[df['dietary_preference'] == 'Vegan']
    else:
        return df


def filter_foods_by_allergies(df: pd.DataFrame, allergies: list) -> pd.DataFrame:
    """
    Filter out foods that contain allergens.
    
    Args:
        df: Food dataset DataFrame
        allergies: List of allergy strings (e.g., ["Nuts", "Dairy"])
    
    Returns:
        Filtered DataFrame
    """
    if not allergies or len(allergies) == 0:
        return df
    
    # Simple keyword-based filtering
    # In a real system, you'd have a proper allergen mapping
    filtered_df = df.copy()
    
    for allergy in allergies:
        allergy_lower = allergy.lower()
        # Remove foods that might contain the allergen
        filtered_df = filtered_df[
            ~filtered_df['food_item'].str.lower().str.contains(allergy_lower, na=False)
        ]
    
    return filtered_df


def get_foods_by_meal_type(df: pd.DataFrame, meal_type: str) -> pd.DataFrame:
    """
    Get foods for a specific meal type.
    
    Args:
        df: Food dataset DataFrame
        meal_type: "Breakfast", "Lunch", "Dinner", or "Snacks"
    
    Returns:
        Filtered DataFrame
    """
    return df[df['meal_type'].str.lower() == meal_type.lower()]
