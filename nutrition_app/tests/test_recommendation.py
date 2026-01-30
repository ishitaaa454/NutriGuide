"""
Tests for recommendation engine.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.recommendation import NutritionRecommender


def test_recommender_initialization():
    """Test recommender initialization."""
    recommender = NutritionRecommender()
    assert recommender.food_df is not None
    assert recommender.diet_rules is not None


def test_generate_meal_plan():
    """Test meal plan generation."""
    recommender = NutritionRecommender()
    
    recommendations = recommender.generate_meal_plan(
        age=30,
        gender="Male",
        weight_kg=70,
        height_cm=170,
        activity_level="Moderately Active",
        goal="Lose weight",
        dietary_preference="Vegetarian",
        medical_conditions=["None"],
        meal_count=3,
        allergies=None
    )
    
    assert "bmi" in recommendations
    assert "bmi_category" in recommendations
    assert "calorie_requirement" in recommendations
    assert "meal_plan" in recommendations
    assert "foods_to_avoid" in recommendations
    assert "health_suggestions" in recommendations
    
    # Check meal plan structure
    meal_plan = recommendations["meal_plan"]
    assert "breakfast" in meal_plan
    assert "lunch" in meal_plan
    assert "dinner" in meal_plan
    assert "snacks" in meal_plan


def test_medical_conditions():
    """Test recommendations with medical conditions."""
    recommender = NutritionRecommender()
    
    recommendations = recommender.generate_meal_plan(
        age=30,
        gender="Female",
        weight_kg=65,
        height_cm=160,
        activity_level="Lightly Active",
        goal="Maintain weight",
        dietary_preference="Vegetarian",
        medical_conditions=["Diabetes"],
        meal_count=3,
        allergies=None
    )
    
    assert recommendations["recommended_diet_type"] is not None
    assert len(recommendations["foods_to_avoid"]) > 0


if __name__ == "__main__":
    test_recommender_initialization()
    test_generate_meal_plan()
    test_medical_conditions()
    print("✅ All recommendation tests passed!")
