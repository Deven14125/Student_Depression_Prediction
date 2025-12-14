import streamlit as st
import pickle
import numpy as np

# Page Configuration
st.set_page_config(
    page_title="Student Depression Prediction",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for UI Enhancement
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    h1 {
        color: #2c3e50;
        text-align: center;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        margin-bottom: 20px;
    }
    .stButton>button {
        width: 100%;
        background-color: #007bff;
        color: white;
        font-size: 18px;
        font-weight: bold;
        padding: 10px;
        border-radius: 8px;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #0056b3;
        color: white;
    }
    .stSelectbox label, .stNumberInput label {
        font-weight: 600;
        color: #34495e;
        font-size: 14px;
    }
    .stSuccess {
        background-color: #d4edda;
        color: #155724;
        padding: 15px;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .stError {
        background-color: #f8d7da;
        color: #721c24;
        padding: 15px;
        border-radius: 5px;
        border: 1px solid #f5c6cb;
    }
    div[data-testid="stExpander"] {
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        background-color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3074/3074046.png", width=100)
    st.title("About Project")
    st.info(
        """
        This application uses a Machine Learning model (SVM) to predict the likelihood of depression in students based on various factors like academic pressure, sleep habits, and more.
        """
    )
    st.markdown("---")
    st.write("Developed for **ML/DL Studies**")


# load model
@st.cache_resource
def load_model():
    with open('Model/svm_model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model


model = load_model()

st.title("🧠 Student Depression Prediction System")
st.markdown("### Please enter the student's details below to assess the risk.")
st.markdown("---")

# input fields
with st.container():
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.subheader("🎓 Personal & Academic Info")
        
        # Grid for Gender and Age
        c1, c2 = st.columns(2)
        with c1:
            gender_options = {'Male': 0, 'Female': 1}
            gender_label = st.selectbox("Gender", list(gender_options.keys()))
            gender = gender_options[gender_label]
        with c2:
            age = st.number_input("Age", min_value=1, max_value=100, step=1, value=20)
        
        degree_map = {
            'B.Pharm':0, 'BSc':1, 'BA':2, 'BCA':3, 'M.Tech':4, 'PhD':5, 'Class 12':6,
            'B.Ed':7, 'LLB':8, 'BE':9, 'M.Ed':10, 'MSc':11, 'BHM':12, 'M.Pharm':13,
            'MCA':14, 'MA':15, 'B.Com':16, 'MD':17, 'MBA':18, 'MBBS':19, 'M.Com':20,
            'B.Arch':21, 'LLM':22, 'B.Tech':23, 'BBA':24, 'ME':25, 'MHM':26, 'Others':27
        }
        degree_label = st.selectbox("Degree", list(degree_map.keys()))
        degree = degree_map[degree_label]
        
        cgpa = st.number_input("CGPA (0.0 - 10.0)", min_value=0.0, max_value=10.0, step=0.01, value=7.5)
        
        academic_pressure_options = {
            'No Pressure': 0,
            'Very Low': 1,
            'Low': 2,
            'Moderate': 3,
            'High': 4,
            'Very High': 5
        }
        academic_pressure_label = st.selectbox("Academic Pressure", list(academic_pressure_options.keys()), index=3)
        academic_pressure = academic_pressure_options[academic_pressure_label]
        
        study_satisfaction_options = {
            'No Satisfaction': 0,
            'Very Low': 1,
            'Low': 2,
            'Moderate': 3,
            'High': 4,
            'Very High': 5
        }
        study_satisfaction_label = st.selectbox("Study Satisfaction", list(study_satisfaction_options.keys()), index=3)
        study_satisfaction = study_satisfaction_options[study_satisfaction_label]

    with col2:
        st.subheader("🛌 Lifestyle & Mental Health")
        
        # Grid for Sleep and Diet
        c3, c4 = st.columns(2)
        with c3:
            sleep_duration_options = {
                'Less than 5 hours': 0,
                '5-6 hours': 1,
                '7-8 hours': 2,
                'More than 8 hours': 3
            }
            sleep_duration_label = st.selectbox("Sleep Duration", list(sleep_duration_options.keys()), index=2)
            sleep_duration = sleep_duration_options[sleep_duration_label]
        with c4:
            diet_map = {
                'Unhealthy': 0,
                'Moderate': 1,
                'Healthy': 2
            }
            dietary_habits_label = st.selectbox("Dietary Habits", list(diet_map.keys()), index=1)
            dietary_habits = diet_map[dietary_habits_label]
            
        work_study_hours = st.number_input("Work/Study Hours per Day", min_value=0.0, step=0.5, value=5.0)
        
        financial_stress_options = {
            'No Stress': 0,
            'Very Low': 1,
            'Low': 2,
            'Moderate': 3,
            'High': 4,
            'Very High': 5
        }
        financial_stress_label = st.selectbox("Financial Stress", list(financial_stress_options.keys()), index=2)
        financial_stress = financial_stress_options[financial_stress_label]
        
        suicidal_thoughts_options = {'No': 0, 'Yes': 1}
        suicidal_thoughts_label = st.selectbox("Have you ever had suicidal thoughts?", list(suicidal_thoughts_options.keys()))
        suicidal_thoughts = suicidal_thoughts_options[suicidal_thoughts_label]
        
        family_history_options = {'No': 0, 'Yes': 1}
        family_history_label = st.selectbox("Family History of Mental Illness", list(family_history_options.keys()))
        family_history = family_history_options[family_history_label]

st.markdown("---")
if st.button("🔍 Predict Depression Risk"):
    features = np.array([[gender, age, academic_pressure, cgpa, study_satisfaction,
						sleep_duration, dietary_habits, degree, suicidal_thoughts,
                        work_study_hours, financial_stress, family_history]])
    
    try:
        with st.spinner('Analyzing data...'):
            prediction = model.predict(features)
        
        st.markdown("<br>", unsafe_allow_html=True)
        if prediction[0] == 1:
            st.error("⚠️ **Prediction Result:** The student is likely to be **DEPRESSED**. Please consult a mental health professional.")
        else:
            st.success("✅ **Prediction Result:** The student is likely **NOT DEPRESSED**. Keep maintaining a healthy lifestyle!")
            
    except Exception as e:
        st.error(f"An error occurred during prediction: {e}")
