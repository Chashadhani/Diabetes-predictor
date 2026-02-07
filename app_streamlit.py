import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Diabetes Detector",
    page_icon="🩺",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 0.75rem;
        font-size: 1.1rem;
        border-radius: 8px;
        border: none;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    .result-box {
        padding: 2rem;
        border-radius: 10px;
        margin-top: 2rem;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
    }
    .positive {
        background-color: #ffebee;
        color: #c62828;
        border: 2px solid #ef5350;
    }
    .negative {
        background-color: #e8f5e9;
        color: #2e7d32;
        border: 2px solid #66bb6a;
    }
    </style>
""", unsafe_allow_html=True)

# Load the model
@st.cache_resource
def load_model():
    try:
        model = joblib.load('PKL File/final_model.pkl')
        return model
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

# Main app
def main():
    st.title("🩺 Comprehensive Diabetes Risk Assessment")
    st.markdown("### Enter patient details to predict diabetes risk")
    st.markdown("---")
    
    # Load model
    model = load_model()
    
    if model is None:
        st.error("Failed to load the model. Please check the file path.")
        return
    
    # Create three columns for comprehensive input
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("📊 Demographics")
        age = st.number_input("Age (years)", min_value=18, max_value=120, value=35)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        ethnicity = st.selectbox("Ethnicity", ["Caucasian", "African American", "Asian", "Hispanic", "Other"])
        education_level = st.selectbox("Education Level", ["High School", "Bachelor", "Master", "PhD", "None"])
        income_level = st.selectbox("Income Level", ["Low", "Middle", "High"])
        employment_status = st.selectbox("Employment Status", ["Employed", "Unemployed", "Self-Employed", "Retired"])
        
        st.subheader("💓 Vital Signs")
        systolic_bp = st.number_input("Systolic BP (mm Hg)", min_value=80, max_value=200, value=120)
        diastolic_bp = st.number_input("Diastolic BP (mm Hg)", min_value=50, max_value=130, value=80)
        heart_rate = st.number_input("Heart Rate (bpm)", min_value=40, max_value=180, value=72)
    
    with col2:
        st.subheader("📈 Lifestyle Factors")
        smoking_status = st.selectbox("Smoking Status", ["Never", "Former", "Current"])
        alcohol_consumption_per_week = st.number_input("Alcohol (drinks/week)", min_value=0, max_value=50, value=2)
        physical_activity_minutes_per_week = st.number_input("Physical Activity (min/week)", min_value=0, max_value=2000, value=150)
        diet_score = st.slider("Diet Quality Score (0-10)", min_value=0, max_value=10, value=5)
        sleep_hours_per_day = st.number_input("Sleep (hours/day)", min_value=0.0, max_value=24.0, value=7.0, step=0.5)
        screen_time_hours_per_day = st.number_input("Screen Time (hours/day)", min_value=0.0, max_value=24.0, value=4.0, step=0.5)
        
        st.subheader("⚖️ Body Measurements")
        bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0, step=0.1)
        waist_to_hip_ratio = st.number_input("Waist-to-Hip Ratio", min_value=0.5, max_value=1.5, value=0.85, step=0.01)
    
    with col3:
        st.subheader("🔬 Lab Results")
        cholesterol_total = st.number_input("Total Cholesterol (mg/dL)", min_value=100, max_value=400, value=190)
        hdl_cholesterol = st.number_input("HDL Cholesterol (mg/dL)", min_value=20, max_value=100, value=50)
        ldl_cholesterol = st.number_input("LDL Cholesterol (mg/dL)", min_value=50, max_value=300, value=110)
        triglycerides = st.number_input("Triglycerides (mg/dL)", min_value=50, max_value=500, value=150)
        
        st.subheader("🏥 Medical History")
        family_history_diabetes = st.selectbox("Family History of Diabetes", ["No", "Yes"])
        hypertension_history = st.selectbox("History of Hypertension", ["No", "Yes"])
        cardiovascular_history = st.selectbox("Cardiovascular History", ["No", "Yes"])
    
    st.markdown("---")
    
    # Prediction button
    if st.button("🔍 Predict Diabetes Risk"):
        # Prepare input data as DataFrame with correct column names
        input_df = pd.DataFrame({
            'age': [age],
            'alcohol_consumption_per_week': [alcohol_consumption_per_week],
            'physical_activity_minutes_per_week': [physical_activity_minutes_per_week],
            'diet_score': [diet_score],
            'sleep_hours_per_day': [sleep_hours_per_day],
            'screen_time_hours_per_day': [screen_time_hours_per_day],
            'bmi': [bmi],
            'waist_to_hip_ratio': [waist_to_hip_ratio],
            'systolic_bp': [systolic_bp],
            'diastolic_bp': [diastolic_bp],
            'heart_rate': [heart_rate],
            'cholesterol_total': [cholesterol_total],
            'hdl_cholesterol': [hdl_cholesterol],
            'ldl_cholesterol': [ldl_cholesterol],
            'triglycerides': [triglycerides],
            'gender': [gender],
            'ethnicity': [ethnicity],
            'education_level': [education_level],
            'income_level': [income_level],
            'smoking_status': [smoking_status],
            'employment_status': [employment_status],
            'family_history_diabetes': [1 if family_history_diabetes == "Yes" else 0],
            'hypertension_history': [1 if hypertension_history == "Yes" else 0],
            'cardiovascular_history': [1 if cardiovascular_history == "Yes" else 0]
        })
        
        # Make prediction
        try:
            prediction = model.predict(input_df)
            probability = model.predict_proba(input_df) if hasattr(model, 'predict_proba') else None
            
            # Display results
            st.markdown("### 📋 Prediction Results")
            
            if prediction[0] == 1:
                st.markdown("""
                    <div class="result-box positive">
                        ⚠️ HIGH RISK - Diabetes Detected
                    </div>
                """, unsafe_allow_html=True)
                
                if probability is not None:
                    st.markdown(f"**Confidence:** {probability[0][1]*100:.2f}%")
                
                st.warning("⚕️ **Recommendation:** Please consult a healthcare professional for proper diagnosis and treatment.")
                
            else:
                st.markdown("""
                    <div class="result-box negative">
                        ✅ LOW RISK - No Diabetes Detected
                    </div>
                """, unsafe_allow_html=True)
                
                if probability is not None:
                    st.markdown(f"**Confidence:** {probability[0][0]*100:.2f}%")
                
                st.success("🎉 **Great!** Keep maintaining a healthy lifestyle.")
            
            # Show probability distribution if available
            if probability is not None:
                st.markdown("### 📊 Probability Distribution")
                prob_df = pd.DataFrame({
                    'Class': ['No Diabetes', 'Diabetes'],
                    'Probability': [probability[0][0], probability[0][1]]
                })
                st.bar_chart(prob_df.set_index('Class'))
                
        except Exception as e:
            st.error(f"Error making prediction: {str(e)}")
    
    # Information sidebar
    with st.sidebar:
        st.header("ℹ️ About")
        st.info("""
        This comprehensive diabetes detection system uses machine learning 
        to predict the likelihood of diabetes based on 24 different health 
        metrics including lifestyle, medical history, and lab results.
        
        **Note:** This is a screening tool only and should not replace 
        professional medical advice.
        """)
        
        st.header("📖 Model Information")
        st.markdown("""
        This model uses **XGBoost** machine learning algorithm to analyze:
        - Demographics (age, gender, ethnicity, etc.)
        - Lifestyle factors (smoking, alcohol, exercise, etc.)
        - Body measurements (BMI, waist-to-hip ratio)
        - Vital signs (blood pressure, heart rate)
        - Lab results (cholesterol, triglycerides)
        - Medical history (family history, hypertension, etc.)
        """)

if __name__ == "__main__":
    main()
