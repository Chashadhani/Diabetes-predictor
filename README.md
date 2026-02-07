# 🩺 Diabetes Detection System

A machine learning-powered web application for predicting diabetes risk based on comprehensive patient health metrics.

## 🚀 Available UIs

This project includes **two different UI options** for running the diabetes detection model:

### 1. Streamlit (Recommended)
- Clean, modern interface with 3-column layout
- Interactive charts
- Comprehensive input forms
- **Run with:** `streamlit run app_streamlit.py`

### 2. Gradio
- Simple, minimalist UI
- Fast loading
- Good for quick demos
- **Run with:** `python app_gradio.py`

## 📦 Installation

1. Install the required dependencies:
```bash
pip3 install -r requirements.txt
```

**Note for Mac users:** If you encounter XGBoost errors, install OpenMP:
```bash
brew install libomp
```

## 🎯 Usage

### Option 1: Streamlit UI
```bash
/Users/piyumal/Library/Python/3.9/bin/streamlit run app_streamlit.py
```
Then open your browser to `http://localhost:8501`

### Option 2: Gradio UI
```bash
python3 app_gradio.py
```
Then open your browser to `http://127.0.0.1:7860`

## 📊 Input Parameters

The model requires **24 comprehensive health metrics**:

### Demographics (6 metrics)
1. **Age** - Age in years
2. **Gender** - Male/Female/Other  
3. **Ethnicity** - Caucasian, African American, Asian, Hispanic, Other
4. **Education Level** - High School, Bachelor, Master, PhD, None
5. **Income Level** - Low, Middle, High
6. **Employment Status** - Employed, Unemployed, Self-Employed, Retired

### Lifestyle Factors (6 metrics)
7. **Smoking Status** - Never, Former, Current
8. **Alcohol Consumption** - Drinks per week
9. **Physical Activity** - Minutes per week
10. **Diet Score** - Quality score from 0-10
11. **Sleep Hours** - Hours per day
12. **Screen Time** - Hours per day

### Body Measurements (2 metrics)
13. **BMI** - Body Mass Index
14. **Waist-to-Hip Ratio** - Waist circumference / hip circumference

### Vital Signs (3 metrics)
15. **Systolic BP** - Systolic blood pressure (mm Hg)
16. **Diastolic BP** - Diastolic blood pressure (mm Hg)
17. **Heart Rate** - Beats per minute

### Lab Results (4 metrics)
18. **Total Cholesterol** - Total cholesterol (mg/dL)
19. **HDL Cholesterol** - High-density lipoprotein (mg/dL)
20. **LDL Cholesterol** - Low-density lipoprotein (mg/dL)
21. **Triglycerides** - Triglyceride levels (mg/dL)

### Medical History (3 metrics)
22. **Family History of Diabetes** - Yes/No
23. **Hypertension History** - Yes/No
24. **Cardiovascular History** - Yes/No

## 🎨 Features

- ✅ Two beautiful UI options
- ✅ Real-time predictions
- ✅ Confidence scores (probability)
- ✅ Input validation
- ✅ Helpful tooltips and guides
- ✅ Professional medical-grade styling

## ⚠️ Disclaimer

This is a screening tool only and should **not replace professional medical advice**. 
Always consult healthcare professionals for proper diagnosis and treatment.

## 🛠️ Technology Stack

- **Backend:** Python, scikit-learn, XGBoost
- **UI Options:** Streamlit / Gradio
- **Model:** Saved as `final_model.pkl`

## 📂 Folder Copy Way (Moving to a Windows PC)

If you want to copy this project to a pen drive and run it on a **Windows** computer, follow these simple steps:

### 1. What to Copy to your Pen Drive
You only need these items:
- ✅ **`PKL File/`** folder (Contains the AI brain)
- ✅ **`app_streamlit.py`** (The main UI)
- ✅ **`requirements.txt`** (The installation list)

### 2. What to Delete (Safe to ignore)
- ❌ **`.venv/`** folder: This folder only works on your current Mac. **Delete it** before copying to the pen drive. It will save a lot of space!
- ❌ **`__pycache__/`**: These are temporary files and should be deleted.

### 3. Steps on the Windows Computer
1. **Install Python:** 
   - Download from [python.org](https://www.python.org/downloads/).
   - **CRITICAL:** During installation, you **MUST** check the box that says **"Add Python to PATH"**.
2. **Open Command Prompt (CMD):**
   - Go to your project folder.
   - Click on the address bar at the top of the folder window, type `cmd` and press **Enter**.
3. **Install the Tools:** 
   - Type this and press Enter:
     ```cmd
     pip install -r requirements.txt
     ```
4. **Launch the App:**
   - Type this and press Enter:
     ```cmd
     streamlit run app_streamlit.py
     ```

**Note:** If you see an error about "Visual C++" or "XGBoost", install the [Microsoft Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe).

---

Made with ❤️ for better health screening
