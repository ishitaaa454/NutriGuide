"""
NutriGuide AI - Streamlit Application

Main UI application for the personalized nutrition recommendation system.
"""

import streamlit as st
import sys
import os
import plotly.graph_objects as go
import plotly.express as px

# Add parent directory to path to import modules
# Get the absolute path to the nutrition_app directory
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from src.recommendation import NutritionRecommender
from src.utils import validate_inputs

# Page configuration
st.set_page_config(
    page_title="NutriGuide AI",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #2E7D32;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables."""
    if 'recommendations' not in st.session_state:
        st.session_state.recommendations = None
    if 'form_submitted' not in st.session_state:
        st.session_state.form_submitted = False


def display_header():
    """Display application header."""
    st.markdown('<h1 class="main-header">🥗 NutriGuide AI</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Personalized Nutrition Recommendation System</p>', unsafe_allow_html=True)
    
    # Disclaimer
    st.markdown("""
    <div class="warning-box">
        <strong>⚠️ Important Disclaimer:</strong> This tool provides educational guidance only and is NOT medical advice. 
        Always consult with a healthcare provider before making significant dietary changes, especially if you have medical conditions.
    </div>
    """, unsafe_allow_html=True)


def create_input_form():
    """Create and display input form."""
    st.header("📋 Health Information Form")
    
    with st.form("nutrition_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.number_input("Age (years)", min_value=1, max_value=120, value=30, step=1)
            gender = st.selectbox("Gender", ["Male", "Female"])
            height_cm = st.number_input("Height (cm)", min_value=50, max_value=250, value=170, step=1)
            weight_kg = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0, value=70.0, step=0.5)
        
        with col2:
            activity_level = st.selectbox(
                "Activity Level",
                ["Sedentary", "Lightly Active", "Moderately Active", "Very Active"]
            )
            goal = st.selectbox(
                "Weight Goal",
                ["Lose weight", "Maintain weight", "Gain weight"]
            )
            meal_count = st.number_input("Meals per day", min_value=3, max_value=6, value=3, step=1)
            dietary_preference = st.selectbox(
                "Dietary Preference",
                ["Vegetarian", "Non-vegetarian", "Vegan"]
            )
        
        st.markdown("---")
        
        # Medical conditions
        st.subheader("Medical Conditions (Optional)")
        medical_conditions = st.multiselect(
            "Select any applicable conditions",
            ["None", "Diabetes", "Hypertension", "High cholesterol"],
            default=["None"]
        )
        
        # Food allergies
        st.subheader("Food Allergies (Optional)")
        allergies_input = st.text_input(
            "Enter food allergies (comma-separated, e.g., Nuts, Dairy, Eggs)",
            value=""
        )
        
        allergies = [a.strip() for a in allergies_input.split(",") if a.strip()] if allergies_input else []
        
        # Submit button
        submitted = st.form_submit_button("🚀 Get My Nutrition Plan", use_container_width=True)
        
        if submitted:
            # Validate inputs
            is_valid, error_msg = validate_inputs(age, weight_kg, height_cm)
            
            if not is_valid:
                st.error(f"❌ {error_msg}")
                return None, None
            
            # Process medical conditions
            if "None" in medical_conditions and len(medical_conditions) > 1:
                medical_conditions = [m for m in medical_conditions if m != "None"]
            
            if not medical_conditions:
                medical_conditions = ["None"]
            
            # Generate recommendations
            try:
                recommender = NutritionRecommender()
                recommendations = recommender.generate_meal_plan(
                    age=age,
                    gender=gender,
                    weight_kg=weight_kg,
                    height_cm=height_cm,
                    activity_level=activity_level,
                    goal=goal,
                    dietary_preference=dietary_preference,
                    medical_conditions=medical_conditions,
                    meal_count=meal_count,
                    allergies=allergies if allergies else None
                )
                
                st.session_state.recommendations = recommendations
                st.session_state.form_submitted = True
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Error generating recommendations: {str(e)}")
                return None, None
        
        return None, None


def display_bmi_chart(bmi: float, bmi_category: str):
    """Display BMI visualization chart."""
    # BMI ranges
    bmi_ranges = {
        "Underweight": (0, 18.5, "#2196F3"),
        "Normal": (18.5, 25, "#4CAF50"),
        "Overweight": (25, 30, "#FF9800"),
        "Obese": (30, 50, "#F44336")
    }
    
    # Create gauge chart
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=bmi,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "BMI"},
        delta={'reference': 22.5},  # Middle of normal range
        gauge={
            'axis': {'range': [None, 40]},
            'bar': {'color': bmi_ranges[bmi_category][2]},
            'steps': [
                {'range': [0, 18.5], 'color': "lightgray"},
                {'range': [18.5, 25], 'color': "gray"},
                {'range': [25, 30], 'color': "lightgray"},
                {'range': [30, 40], 'color': "gray"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 30
            }
        }
    ))
    
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=40, b=20))
    return fig


def display_calorie_chart(bmr: float, tdee: float, adjusted: float, goal: str):
    """Display calorie breakdown chart."""
    labels = ["BMR\n(Base)", "TDEE\n(With Activity)", "Adjusted\n(For Goal)"]
    values = [bmr, tdee, adjusted]
    
    fig = go.Figure(data=[
        go.Bar(
            x=labels,
            y=values,
            marker_color=['#2196F3', '#4CAF50', '#FF9800'],
            text=[f"{v:.0f} kcal" for v in values],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title="Calorie Breakdown",
        xaxis_title="",
        yaxis_title="Calories (kcal)",
        height=350,
        showlegend=False
    )
    
    return fig


def display_meal_distribution_chart(meal_plan: dict):
    """Display meal distribution pie chart."""
    meal_types = []
    meal_counts = []
    
    for meal_type, items in meal_plan.items():
        if items:
            meal_types.append(meal_type.capitalize())
            meal_counts.append(len(items))
    
    if not meal_types:
        return None
    
    fig = go.Figure(data=[go.Pie(
        labels=meal_types,
        values=meal_counts,
        hole=0.4,
        marker_colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    )])
    
    fig.update_layout(
        title="Meal Distribution",
        height=300,
        showlegend=True
    )
    
    return fig


def display_results():
    """Display recommendation results."""
    if st.session_state.recommendations is None:
        return
    
    rec = st.session_state.recommendations
    
    st.header("📊 Your Personalized Nutrition Plan")
    st.markdown("---")
    
    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("BMI", f"{rec['bmi']}", f"{rec['bmi_category']}")
    
    with col2:
        st.metric("Daily Calories", f"{rec['calorie_requirement']:.0f} kcal", rec['goal'])
    
    with col3:
        st.metric("BMR", f"{rec['bmr']:.0f} kcal", "Base Metabolic Rate")
    
    with col4:
        st.metric("TDEE", f"{rec['tdee']:.0f} kcal", "Total Daily Energy")
    
    st.markdown("---")
    
    # Charts Row
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(display_bmi_chart(rec['bmi'], rec['bmi_category']), use_container_width=True)
    
    with col2:
        st.plotly_chart(display_calorie_chart(
            rec['bmr'], rec['tdee'], rec['calorie_requirement'], rec['goal']
        ), use_container_width=True)
    
    # BMI Category Info
    st.info(f"**BMI Category:** {rec['bmi_category']} - {rec['bmi_description']}")
    
    st.markdown("---")
    
    # Recommended Diet Type
    st.subheader("🍽️ Recommended Diet Type")
    st.success(f"**{rec['recommended_diet_type']}**")
    
    st.markdown("---")
    
    # Meal Plan
    st.subheader("📅 Your Meal Plan")
    
    meal_cols = st.columns(4)
    meal_types = ["breakfast", "lunch", "dinner", "snacks"]
    meal_icons = ["🌅", "☀️", "🌙", "🍎"]
    
    for idx, (meal_type, icon) in enumerate(zip(meal_types, meal_icons)):
        with meal_cols[idx]:
            st.markdown(f"### {icon} {meal_type.capitalize()}")
            if rec['meal_plan'][meal_type]:
                for item in rec['meal_plan'][meal_type]:
                    st.markdown(f"• {item}")
            else:
                st.markdown("*No items selected*")
    
    # Meal Distribution Chart
    meal_dist_chart = display_meal_distribution_chart(rec['meal_plan'])
    if meal_dist_chart:
        st.plotly_chart(meal_dist_chart, use_container_width=True)
    
    st.markdown("---")
    
    # Foods to Avoid
    if rec['foods_to_avoid']:
        st.subheader("🚫 Foods to Avoid")
        avoid_cols = st.columns(min(len(rec['foods_to_avoid']), 4))
        for idx, food in enumerate(rec['foods_to_avoid']):
            with avoid_cols[idx % len(avoid_cols)]:
                st.markdown(f"❌ {food}")
    
    st.markdown("---")
    
    # Health Suggestions
    st.subheader("💡 Health Suggestions")
    for suggestion in rec['health_suggestions']:
        st.markdown(f"• {suggestion}")
    
    st.markdown("---")
    
    # Reset button
    if st.button("🔄 Start New Assessment", use_container_width=True):
        st.session_state.recommendations = None
        st.session_state.form_submitted = False
        st.rerun()


def main():
    """Main application function."""
    initialize_session_state()
    display_header()
    
    if not st.session_state.form_submitted:
        create_input_form()
    else:
        display_results()
        
        # Sidebar with additional info
        with st.sidebar:
            st.header("ℹ️ About NutriGuide AI")
            st.markdown("""
            NutriGuide AI helps you create personalized nutrition plans based on:
            - Your BMI and body metrics
            - Activity level and goals
            - Medical conditions
            - Dietary preferences
            
            **Remember:** This is educational guidance, not medical advice.
            """)
            
            st.markdown("---")
            st.header("📈 Understanding Your Results")
            st.markdown("""
            **BMI Categories:**
            - Underweight: < 18.5
            - Normal: 18.5 - 24.9
            - Overweight: 25 - 29.9
            - Obese: ≥ 30
            
            **Calorie Terms:**
            - **BMR:** Calories burned at rest
            - **TDEE:** Total calories including activity
            - **Adjusted:** Modified for your goal
            """)


if __name__ == "__main__":
    main()
