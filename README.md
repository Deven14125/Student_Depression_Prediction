# 🧠 Student Depression Prediction System

## 📌 Overview
**Student Depression Prediction** is a machine learning-powered web application designed to assess the risk of depression in students. Built with **Streamlit**, the application analyzes various personal, academic, and lifestyle factors to provide an instant prediction.

The system currently utilizes a **Support Vector Machine (SVM)** model to classify students into "Depressed" or "Not Depressed" categories based on their inputs.

## 🚀 Features
- **Interactive Web Interface:** User-friendly form for easy data entry.
- **ML-Powered Predictions:** Uses a pre-trained SVM model for accurate risk assessment.
- **Comprehensive Analysis:** Considers multiple factors including academic pressure, sleep habits, and financial stress.
- **Instant Feedback:** Provides immediate results with visual indicators.

## 🛠️ Tech Stack
- **Frontend:** Streamlit
- **Machine Learning:** Scikit-learn (SVM), XGBoost (available in repository)
- **Data Processing:** NumPy, Pandas
- **Language:** Python 3.x

## 📂 Project Structure
```
Student_Depression_Prediction/
│── CSV/
│   └── student_depression.csv  # Dataset used for training
│── Model/
│   ├── svm_model.pkl           # Active model used in app.py
│   └── xgb_model.pkl           # Alternative trained model
│── app.py                      # Main Streamlit application source code
│── requirements.txt            # Python dependencies
│── .gitignore                  # Files to exclude from Git
│── README.md                   # Project documentation
```

## 📋 Input Parameters
The application takes the following inputs to generate a prediction:
- **Personal:** Gender, Age
- **Academic:** Degree, CGPA, Academic Pressure, Study Satisfaction
- **Lifestyle:** Sleep Duration, Dietary Habits, Work/Study Hours
- **Mental Health:** Financial Stress, Suicidal Thoughts, Family History of Mental Illness

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Deven14125/Student_Depression_Prediction.git
cd Student_Depression_Prediction
```

### 2️⃣ Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application
```bash
streamlit run app.py
```

## 📊 Model Information
The application loads the `svm_model.pkl` by default. The repository also contains an `xgb_model.pkl` (XGBoost) which can be integrated by modifying the model loading section in `app.py`.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📜 License
This project is licensed under the MIT License.