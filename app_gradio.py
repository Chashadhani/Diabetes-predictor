import gradio as gr
import joblib
import numpy as np
import pandas as pd

# Load the model
def load_model():
    try:
        model = joblib.load('PKL File/final_model.pkl')
        return model
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        return None

model = load_model()

def predict_diabetes(age, gender, ethnicity, education_level, income_level, employment_status,
                     smoking_status, alcohol_consumption_per_week, physical_activity_minutes_per_week,
                     diet_score, sleep_hours_per_day, screen_time_hours_per_day,
                     bmi, waist_to_hip_ratio, systolic_bp, diastolic_bp, heart_rate,
                     cholesterol_total, hdl_cholesterol, ldl_cholesterol, triglycerides,
                     family_history_diabetes, hypertension_history, cardiovascular_history):
    """
    Make diabetes prediction based on input parameters
    """
    if model is None:
        return "Error: Model not loaded", ""
    
    try:
        # Prepare input data as DataFrame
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
        prediction = model.predict(input_df)
        
        # Get probability if available
        if hasattr(model, 'predict_proba'):
            probability = model.predict_proba(input_df)
            confidence = probability[0][prediction[0]] * 100
            
            if prediction[0] == 1:
                result = f"⚠️ HIGH RISK - Diabetes Detected"
                recommendation = f"Confidence: {confidence:.2f}%\n\n⚕️ Recommendation: Please consult a healthcare professional for proper diagnosis and treatment."
            else:
                result = f"✅ LOW RISK - No Diabetes Detected"
                recommendation = f"Confidence: {confidence:.2f}%\n\n🎉 Great! Keep maintaining a healthy lifestyle."
        else:
            if prediction[0] == 1:
                result = f"⚠️ HIGH RISK - Diabetes Detected"
                recommendation = "⚕️ Recommendation: Please consult a healthcare professional for proper diagnosis and treatment."
            else:
                result = f"✅ LOW RISK - No Diabetes Detected"
                recommendation = "🎉 Great! Keep maintaining a healthy lifestyle."
        
        return result, recommendation
        
    except Exception as e:
        return f"Error: {str(e)}", ""

# Create Gradio interface
with gr.Blocks(theme=gr.themes.Soft(), title="Diabetes Detector") as demo:
    gr.Markdown(
        """
        # 🩺 Comprehensive Diabetes Risk Assessment
        ### Enter patient details to predict diabetes risk
        
        This system uses XGBoost machine learning to predict the likelihood of diabetes based on 24 health metrics.
        **Note:** This is a screening tool only and should not replace professional medical advice.
        """
    )
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("### 📊 Demographics")
            age = gr.Slider(label="Age (years)", minimum=18, maximum=120, value=35)
            gender = gr.Dropdown(label="Gender", choices=["Male", "Female", "Other"], value="Male")
            ethnicity = gr.Dropdown(label="Ethnicity", choices=["Caucasian", "African American", "Asian", "Hispanic", "Other"], value="Caucasian")
            education_level = gr.Dropdown(label="Education Level", choices=["High School", "Bachelor", "Master", "PhD", "None"], value="Bachelor")
            income_level = gr.Dropdown(label="Income Level", choices=["Low", "Middle", "High"], value="Middle")
            employment_status = gr.Dropdown(label="Employment Status", choices=["Employed", "Unemployed", "Self-Employed", "Retired"], value="Employed")
            
            gr.Markdown("### 💓 Vital Signs")
            systolic_bp = gr.Slider(label="Systolic BP (mm Hg)", minimum=80, maximum=200, value=120)
            diastolic_bp = gr.Slider(label="Diastolic BP (mm Hg)", minimum=50, maximum=130, value=80)
            heart_rate = gr.Slider(label="Heart Rate (bpm)", minimum=40, maximum=180, value=72)
        
        with gr.Column():
            gr.Markdown("### 📈 Lifestyle Factors")
            smoking_status = gr.Dropdown(label="Smoking Status", choices=["Never", "Former", "Current"], value="Never")
            alcohol_consumption_per_week = gr.Slider(label="Alcohol (drinks/week)", minimum=0, maximum=50, value=2)
            physical_activity_minutes_per_week = gr.Slider(label="Physical Activity (min/week)", minimum=0, maximum=2000, value=150, step=10)
            diet_score = gr.Slider(label="Diet Quality Score (0-10)", minimum=0, maximum=10, value=5)
            sleep_hours_per_day = gr.Slider(label="Sleep (hours/day)", minimum=0, maximum=24, value=7, step=0.5)
            screen_time_hours_per_day = gr.Slider(label="Screen Time (hours/day)", minimum=0, maximum=24, value=4, step=0.5)
            
            gr.Markdown("### ⚖️ Body Measurements")
            bmi = gr.Slider(label="BMI", minimum=10.0, maximum=60.0, value=25.0, step=0.1)
            waist_to_hip_ratio = gr.Slider(label="Waist-to-Hip Ratio", minimum=0.5, maximum=1.5, value=0.85, step=0.01)
        
        with gr.Column():
            gr.Markdown("### 🔬 Lab Results")
            cholesterol_total = gr.Slider(label="Total Cholesterol (mg/dL)", minimum=100, maximum=400, value=190)
            hdl_cholesterol = gr.Slider(label="HDL Cholesterol (mg/dL)", minimum=20, maximum=100, value=50)
            ldl_cholesterol = gr.Slider(label="LDL Cholesterol (mg/dL)", minimum=50, maximum=300, value=110)
            triglycerides = gr.Slider(label="Triglycerides (mg/dL)", minimum=50, maximum=500, value=150)
            
            gr.Markdown("### 🏥 Medical History")
            family_history_diabetes = gr.Dropdown(label="Family History of Diabetes", choices=["No", "Yes"], value="No")
            hypertension_history = gr.Dropdown(label="History of Hypertension", choices=["No", "Yes"], value="No")
            cardiovascular_history = gr.Dropdown(label="Cardiovascular History", choices=["No", "Yes"], value="No")
    
    predict_btn = gr.Button("🔍 Predict Diabetes Risk", variant="primary", size="lg")
    
    with gr.Row():
        with gr.Column():
            result_output = gr.Textbox(label="Prediction Result", lines=2)
        with gr.Column():
            recommendation_output = gr.Textbox(label="Recommendation", lines=4)
    
    # Set up the prediction function
    predict_btn.click(
        fn=predict_diabetes,
        inputs=[age, gender, ethnicity, education_level, income_level, employment_status,
                smoking_status, alcohol_consumption_per_week, physical_activity_minutes_per_week,
                diet_score, sleep_hours_per_day, screen_time_hours_per_day,
                bmi, waist_to_hip_ratio, systolic_bp, diastolic_bp, heart_rate,
                cholesterol_total, hdl_cholesterol, ldl_cholesterol, triglycerides,
                family_history_diabetes, hypertension_history, cardiovascular_history],
        outputs=[result_output, recommendation_output]
    )
    
    gr.Markdown(
        """
        ---
        ### 📖 About This Model
        This model uses **XGBoost** machine learning algorithm to analyze:
        - **Demographics:** Age, gender, ethnicity, education, income, employment
        - **Lifestyle:** Smoking, alcohol, physical activity, diet, sleep, screen time
        - **Body Measurements:** BMI, waist-to-hip ratio
        - **Vital Signs:** Blood pressure, heart rate
        - **Lab Results:** Cholesterol levels, triglycerides
        - **Medical History:** Family history, hypertension, cardiovascular history
        """
    )

if __name__ == "__main__":
    demo.launch(share=False, server_name="127.0.0.1", server_port=7860)
