"""
Tests for BMI calculation module.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.bmi import calculate_bmi, categorize_bmi, get_bmi_info


def test_calculate_bmi():
    """Test BMI calculation."""
    # Normal weight example: 70 kg, 170 cm
    bmi = calculate_bmi(70, 170)
    assert 24.0 < bmi < 24.5, f"Expected BMI around 24.2, got {bmi}"
    
    # Overweight example: 80 kg, 170 cm
    bmi = calculate_bmi(80, 170)
    assert 27.0 < bmi < 28.0, f"Expected BMI around 27.7, got {bmi}"


def test_categorize_bmi():
    """Test BMI categorization."""
    # Underweight
    category, desc = categorize_bmi(17.0)
    assert category == "Underweight"
    
    # Normal
    category, desc = categorize_bmi(22.0)
    assert category == "Normal"
    
    # Overweight
    category, desc = categorize_bmi(27.0)
    assert category == "Overweight"
    
    # Obese
    category, desc = categorize_bmi(32.0)
    assert category == "Obese"


def test_get_bmi_info():
    """Test complete BMI info function."""
    info = get_bmi_info(70, 170)
    assert "bmi" in info
    assert "category" in info
    assert "description" in info
    assert info["bmi"] > 0


if __name__ == "__main__":
    test_calculate_bmi()
    test_categorize_bmi()
    test_get_bmi_info()
    print("✅ All BMI tests passed!")
