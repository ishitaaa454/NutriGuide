"""
Tests for calorie calculation module.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.calories import (
    calculate_bmr, get_activity_multiplier, calculate_tdee,
    adjust_calories_for_goal, get_calorie_requirement
)


def test_calculate_bmr():
    """Test BMR calculation."""
    # Male, 30 years, 70 kg, 170 cm
    bmr_male = calculate_bmr(70, 170, 30, "Male")
    assert 1600 < bmr_male < 1800, f"Expected BMR around 1700, got {bmr_male}"
    
    # Female, 30 years, 60 kg, 160 cm
    bmr_female = calculate_bmr(60, 160, 30, "Female")
    assert 1300 < bmr_female < 1500, f"Expected BMR around 1400, got {bmr_female}"


def test_get_activity_multiplier():
    """Test activity multiplier."""
    assert get_activity_multiplier("Sedentary") == 1.2
    assert get_activity_multiplier("Lightly Active") == 1.375
    assert get_activity_multiplier("Moderately Active") == 1.55
    assert get_activity_multiplier("Very Active") == 1.725


def test_calculate_tdee():
    """Test TDEE calculation."""
    tdee = calculate_tdee(70, 170, 30, "Male", "Moderately Active")
    assert tdee > 0
    # TDEE should be higher than BMR
    bmr = calculate_bmr(70, 170, 30, "Male")
    assert tdee > bmr


def test_adjust_calories_for_goal():
    """Test calorie adjustment for goals."""
    base_tdee = 2000
    
    # Lose weight
    adjusted = adjust_calories_for_goal(base_tdee, "Lose weight")
    assert adjusted == base_tdee - 500
    
    # Gain weight
    adjusted = adjust_calories_for_goal(base_tdee, "Gain weight")
    assert adjusted == base_tdee + 300
    
    # Maintain weight
    adjusted = adjust_calories_for_goal(base_tdee, "Maintain weight")
    assert adjusted == base_tdee


def test_get_calorie_requirement():
    """Test complete calorie requirement function."""
    info = get_calorie_requirement(70, 170, 30, "Male", "Moderately Active", "Lose weight")
    assert "bmr" in info
    assert "tdee" in info
    assert "adjusted_calories" in info
    assert info["adjusted_calories"] > 0


if __name__ == "__main__":
    test_calculate_bmr()
    test_get_activity_multiplier()
    test_calculate_tdee()
    test_adjust_calories_for_goal()
    test_get_calorie_requirement()
    print("✅ All calorie tests passed!")
