# 🥗 NutriGuide AI – Personalized Nutrition Recommendation System

A comprehensive Python-based system that provides personalized diet plans and nutrition guidance based on user health metrics, activity levels, medical conditions, and dietary preferences.

## ⚠️ Important Disclaimer

**This tool provides educational guidance only and is NOT medical advice.** Always consult with a healthcare provider before making significant dietary changes, especially if you have medical conditions.

## 📋 Features

- **BMI Calculation**: Automatic BMI calculation and categorization
- **Calorie Estimation**: BMR and TDEE calculation with activity level adjustments
- **Personalized Meal Plans**: Custom meal suggestions based on multiple factors
- **Medical Condition Support**: Specialized recommendations for Diabetes, Hypertension, and High Cholesterol
- **Dietary Preferences**: Support for Vegetarian, Non-vegetarian, and Vegan diets
- **Interactive UI**: Beautiful Streamlit-based web interface with charts and visualizations
- **Food Allergy Support**: Filter out allergens from recommendations

## 🏗️ Project Structure

```
nutrition_app/
│
├── data/
│   └── food_dataset.csv          # Food database with nutritional information
│
├── models/
│   └── diet_rules.json           # Diet rules and recommendations
│
├── src/
│   ├── __init__.py
│   ├── bmi.py                    # BMI calculation module
│   ├── calories.py               # Calorie calculation module
│   ├── recommendation.py         # Main recommendation engine
│   ├── preprocess.py             # Data preprocessing utilities
│   └── utils.py                  # Helper functions
│
├── ui/
│   ├── __init__.py
│   └── app_streamlit.py          # Streamlit web application
│
├── tests/
│   ├── __init__.py
│   ├── test_bmi.py               # BMI module tests
│   ├── test_calories.py          # Calorie module tests
│   └── test_recommendation.py    # Recommendation engine tests
│
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or navigate to the project directory:**
   ```bash
   cd nutrition_app
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Running the Application

1. **Start the Streamlit app:**
   ```bash
   streamlit run ui/app_streamlit.py
   ```

2. **Open your browser:**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in the terminal

3. **Fill out the form:**
   - Enter your age, gender, height, and weight
   - Select your activity level and weight goal
   - Choose dietary preferences
   - Add any medical conditions (optional)
   - Specify food allergies (optional)

4. **View your personalized plan:**
   - BMI calculation and category
   - Daily calorie requirements
   - Recommended meal plan
   - Foods to avoid
   - Health suggestions

### Running Tests

Run individual test files:
```bash
python tests/test_bmi.py
python tests/test_calories.py
python tests/test_recommendation.py
```

## 📊 Calculation Logic

### BMI Calculation
```
BMI = weight (kg) / (height (m))²

Categories:
- Underweight: BMI < 18.5
- Normal: 18.5 ≤ BMI < 25
- Overweight: 25 ≤ BMI < 30
- Obese: BMI ≥ 30
```

### Calorie Calculation
Uses the **Mifflin-St Jeor Equation** for BMR:
- **Men**: BMR = 10 × weight(kg) + 6.25 × height(cm) - 5 × age + 5
- **Women**: BMR = 10 × weight(kg) + 6.25 × height(cm) - 5 × age - 161

**TDEE** (Total Daily Energy Expenditure):
```
TDEE = BMR × Activity Multiplier
```

**Activity Multipliers:**
- Sedentary: 1.2
- Lightly Active: 1.375
- Moderately Active: 1.55
- Very Active: 1.725

**Goal Adjustments:**
- Lose weight: TDEE - 500 kcal
- Maintain weight: TDEE (no change)
- Gain weight: TDEE + 300 kcal

## 🎯 Core Modules

### `bmi.py`
- `calculate_bmi()`: Calculate BMI from weight and height
- `categorize_bmi()`: Categorize BMI into health categories
- `get_bmi_info()`: Get complete BMI information

### `calories.py`
- `calculate_bmr()`: Calculate Basal Metabolic Rate
- `calculate_tdee()`: Calculate Total Daily Energy Expenditure
- `adjust_calories_for_goal()`: Adjust calories based on weight goal
- `get_calorie_requirement()`: Get complete calorie information

### `recommendation.py`
- `NutritionRecommender`: Main recommendation engine class
- `generate_meal_plan()`: Generate personalized meal plan
- Handles meal selection, food filtering, and health suggestions

### `preprocess.py`
- `load_food_dataset()`: Load food data from CSV
- `load_diet_rules()`: Load diet rules from JSON
- `filter_foods_by_preference()`: Filter foods by dietary preference
- `filter_foods_by_allergies()`: Filter out allergens

## 📦 Dependencies

- **streamlit** (≥1.28.0): Web application framework
- **pandas** (≥2.0.0): Data manipulation and analysis
- **numpy** (≥1.24.0): Numerical computing
- **scikit-learn** (≥1.3.0): Machine learning utilities (optional)
- **matplotlib** (≥3.7.0): Plotting library
- **plotly** (≥5.15.0): Interactive charts

## 🔧 Customization

### Adding New Foods
Edit `data/food_dataset.csv` to add new food items with:
- Meal type (Breakfast, Lunch, Dinner, Snacks)
- Calories per 100g
- Category
- Dietary preference compatibility
- Medical condition suitability

### Modifying Diet Rules
Edit `models/diet_rules.json` to customize:
- BMI category recommendations
- Goal-specific adjustments
- Medical condition guidelines
- Dietary preference rules

## 🧪 Testing

The project includes unit tests for core functionality:
- BMI calculations
- Calorie calculations
- Recommendation engine
- Data preprocessing

Run tests to verify everything works correctly.

## 📝 Example Output

```
BMI: 24.2 (Normal)
Calorie Need: 2100 kcal/day
Goal: Weight Loss

Meal Plan:
Breakfast: Oats, Fruits, Greek yogurt
Lunch: Brown rice, Mixed vegetables, Lentils
Dinner: Vegetable soup, Salad greens
Snacks: Nuts, Fresh fruits

Foods to Avoid:
- Sugary drinks
- Processed foods
- High-fat snacks

Health Suggestions:
- Aim for gradual weight loss (0.5-1 kg per week)
- Stay hydrated - drink at least 8 glasses of water daily
- Combine diet with regular physical activity
```

## 🤝 Contributing

This is an educational project. Feel free to:
- Add more food items to the dataset
- Improve recommendation algorithms
- Enhance the UI/UX
- Add more medical condition support

## 📄 License

This project is for educational purposes only.

## 🙏 Acknowledgments

- BMI calculations based on WHO standards
- BMR calculations using Mifflin-St Jeor Equation
- Dietary guidelines inspired by nutritional science

## 📞 Support

For issues or questions, please refer to the code comments or create an issue in the repository.

---

**Remember**: This tool is for educational purposes only. Always consult healthcare professionals for medical advice.
