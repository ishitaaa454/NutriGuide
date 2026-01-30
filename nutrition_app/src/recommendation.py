"""
Recommendation Engine Module

This module generates personalized meal plans and nutrition recommendations.
"""

import pandas as pd
from typing import Dict, List, Optional
from .preprocess import load_food_dataset, load_diet_rules, filter_foods_by_preference, filter_foods_by_allergies, get_foods_by_meal_type
from .bmi import get_bmi_info
from .calories import get_calorie_requirement


class NutritionRecommender:
    """Main recommendation engine for nutrition plans."""
    
    def __init__(self):
        """Initialize the recommender with data and rules."""
        self.food_df = load_food_dataset()
        self.diet_rules = load_diet_rules()
    
    def generate_meal_plan(self, age: int, gender: str, weight_kg: float, 
                          height_cm: float, activity_level: str, goal: str,
                          dietary_preference: str, medical_conditions: List[str],
                          meal_count: int = 3, allergies: Optional[List[str]] = None) -> Dict:
        """
        Generate a personalized meal plan.
        
        Args:
            age: Age in years
            gender: "Male" or "Female"
            weight_kg: Weight in kilograms
            height_cm: Height in centimeters
            activity_level: Activity level string
            goal: Weight goal
            dietary_preference: Dietary preference
            medical_conditions: List of medical conditions
            meal_count: Number of meals per day (default: 3)
            allergies: List of food allergies (optional)
        
        Returns:
            Dictionary with complete recommendations
        """
        # Calculate BMI
        bmi_info = get_bmi_info(weight_kg, height_cm)
        bmi_category = bmi_info["category"]
        
        # Calculate calorie requirements
        calorie_info = get_calorie_requirement(
            weight_kg, height_cm, age, gender, activity_level, goal
        )
        target_calories = calorie_info["adjusted_calories"]
        
        # Filter foods based on preferences and allergies
        filtered_foods = filter_foods_by_preference(self.food_df, dietary_preference)
        if allergies:
            filtered_foods = filter_foods_by_allergies(filtered_foods, allergies)
        
        # Get meal distribution based on BMI category
        meal_dist = self.diet_rules["bmi_categories"][bmi_category]["meal_distribution"]
        
        # Generate meals
        meal_plan = self._create_meal_plan(
            filtered_foods, target_calories, meal_dist, meal_count,
            bmi_category, goal, medical_conditions
        )
        
        # Get foods to avoid
        foods_to_avoid = self._get_foods_to_avoid(medical_conditions, goal)
        
        # Get health suggestions
        health_suggestions = self._get_health_suggestions(
            bmi_category, goal, medical_conditions, calorie_info
        )
        
        # Determine recommended diet type
        diet_type = self._determine_diet_type(
            bmi_category, goal, medical_conditions, dietary_preference
        )
        
        return {
            "bmi": bmi_info["bmi"],
            "bmi_category": bmi_category,
            "bmi_description": bmi_info["description"],
            "calorie_requirement": target_calories,
            "bmr": calorie_info["bmr"],
            "tdee": calorie_info["tdee"],
            "recommended_diet_type": diet_type,
            "meal_plan": meal_plan,
            "foods_to_avoid": foods_to_avoid,
            "health_suggestions": health_suggestions,
            "goal": goal
        }
    
    def _create_meal_plan(self, foods_df: pd.DataFrame, target_calories: float,
                         meal_dist: Dict, meal_count: int, bmi_category: str,
                         goal: str, medical_conditions: List[str]) -> Dict:
        """
        Create a meal plan based on calorie requirements and preferences.
        
        Args:
            foods_df: Filtered food DataFrame
            target_calories: Target daily calories
            meal_dist: Meal distribution dictionary
            meal_count: Number of meals per day
            bmi_category: BMI category
            goal: Weight goal
            medical_conditions: List of medical conditions
        
        Returns:
            Dictionary with meal plan
        """
        meal_plan = {
            "breakfast": [],
            "lunch": [],
            "dinner": [],
            "snacks": []
        }
        
        # Calculate calories per meal
        breakfast_cals = target_calories * meal_dist.get("breakfast", 0.25)
        lunch_cals = target_calories * meal_dist.get("lunch", 0.35)
        dinner_cals = target_calories * meal_dist.get("dinner", 0.30)
        snacks_cals = target_calories * meal_dist.get("snacks", 0.10)
        
        # Select foods for each meal type
        meal_plan["breakfast"] = self._select_foods_for_meal(
            foods_df, "Breakfast", breakfast_cals, medical_conditions
        )
        meal_plan["lunch"] = self._select_foods_for_meal(
            foods_df, "Lunch", lunch_cals, medical_conditions
        )
        meal_plan["dinner"] = self._select_foods_for_meal(
            foods_df, "Dinner", dinner_cals, medical_conditions
        )
        
        if meal_count > 3:
            meal_plan["snacks"] = self._select_foods_for_meal(
                foods_df, "Snacks", snacks_cals, medical_conditions
            )
        
        return meal_plan
    
    def _select_foods_for_meal(self, foods_df: pd.DataFrame, meal_type: str,
                               target_calories: float, medical_conditions: List[str]) -> List[str]:
        """
        Select appropriate foods for a meal type.
        
        Args:
            foods_df: Food DataFrame
            meal_type: Meal type string
            target_calories: Target calories for this meal
            medical_conditions: List of medical conditions
        
        Returns:
            List of selected food items
        """
        meal_foods = get_foods_by_meal_type(foods_df, meal_type)
        
        if len(meal_foods) == 0:
            return []
        
        # Simple selection: pick 2-3 diverse foods
        selected = []
        max_items = 3
        
        # Prioritize foods suitable for medical conditions
        if medical_conditions and "None" not in medical_conditions:
            for condition in medical_conditions:
                if condition in self.diet_rules["medical_conditions"]:
                    recommended = self.diet_rules["medical_conditions"][condition]["recommended"]
                    # Filter foods that match recommendations
                    for food in meal_foods['food_item'].values:
                        if any(rec.lower() in food.lower() for rec in recommended):
                            if food not in selected:
                                selected.append(food)
                                if len(selected) >= max_items:
                                    break
        
        # Fill remaining slots with diverse foods
        remaining = max_items - len(selected)
        if remaining > 0:
            available = meal_foods[~meal_foods['food_item'].isin(selected)]
            if len(available) > 0:
                selected.extend(available['food_item'].head(remaining).tolist())
        
        return selected[:max_items]
    
    def _get_foods_to_avoid(self, medical_conditions: List[str], goal: str) -> List[str]:
        """
        Get list of foods to avoid based on conditions and goal.
        
        Args:
            medical_conditions: List of medical conditions
            goal: Weight goal
        
        Returns:
            List of foods to avoid
        """
        avoid_list = []
        
        # Add foods to avoid based on medical conditions
        if medical_conditions and "None" not in medical_conditions:
            for condition in medical_conditions:
                if condition in self.diet_rules["medical_conditions"]:
                    avoid_list.extend(
                        self.diet_rules["medical_conditions"][condition]["avoid"]
                    )
        
        # Add foods to avoid based on goal
        if goal in self.diet_rules["goals"]:
            avoid_list.extend(self.diet_rules["goals"][goal]["avoid"])
        
        # Remove duplicates
        return list(set(avoid_list))
    
    def _get_health_suggestions(self, bmi_category: str, goal: str,
                               medical_conditions: List[str], calorie_info: Dict) -> List[str]:
        """
        Generate health suggestions based on user profile.
        
        Args:
            bmi_category: BMI category
            goal: Weight goal
            medical_conditions: List of medical conditions
            calorie_info: Calorie information dictionary
        
        Returns:
            List of health suggestions
        """
        suggestions = []
        
        # BMI-based suggestions
        if bmi_category == "Underweight":
            suggestions.append("Focus on nutrient-dense foods to gain weight healthily.")
            suggestions.append("Include healthy fats like nuts, avocados, and olive oil.")
        elif bmi_category in ["Overweight", "Obese"]:
            suggestions.append("Aim for gradual weight loss (0.5-1 kg per week).")
            suggestions.append("Stay hydrated - drink at least 8 glasses of water daily.")
            suggestions.append("Combine diet with regular physical activity.")
        else:
            suggestions.append("Maintain your current healthy lifestyle.")
        
        # Goal-based suggestions
        if "lose" in goal.lower():
            suggestions.append("Eat smaller, frequent meals to maintain metabolism.")
            suggestions.append("Include high-fiber foods to feel full longer.")
        elif "gain" in goal.lower():
            suggestions.append("Eat calorie-dense, nutritious foods.")
            suggestions.append("Consider strength training to build muscle mass.")
        
        # Medical condition suggestions
        if medical_conditions and "None" not in medical_conditions:
            for condition in medical_conditions:
                if condition in self.diet_rules["medical_conditions"]:
                    focus = self.diet_rules["medical_conditions"][condition]["focus"]
                    suggestions.append(f"For {condition}: {focus}")
        
        # General suggestions
        suggestions.append("Eat a variety of colorful fruits and vegetables daily.")
        suggestions.append("Limit processed foods and added sugars.")
        suggestions.append("Get adequate sleep (7-9 hours) for optimal health.")
        
        return suggestions
    
    def _determine_diet_type(self, bmi_category: str, goal: str,
                            medical_conditions: List[str], dietary_preference: str) -> str:
        """
        Determine the recommended diet type.
        
        Args:
            bmi_category: BMI category
            goal: Weight goal
            medical_conditions: List of medical conditions
            dietary_preference: Dietary preference
        
        Returns:
            Recommended diet type string
        """
        diet_parts = [dietary_preference]
        
        if medical_conditions and "None" not in medical_conditions:
            if "Diabetes" in medical_conditions:
                diet_parts.append("Low-GI")
            if "Hypertension" in medical_conditions:
                diet_parts.append("Low-Sodium")
            if "High cholesterol" in medical_conditions:
                diet_parts.append("Heart-Healthy")
        
        if "lose" in goal.lower():
            diet_parts.append("Calorie-Controlled")
        elif "gain" in goal.lower():
            diet_parts.append("Calorie-Dense")
        
        return " + ".join(diet_parts) + " Diet"
