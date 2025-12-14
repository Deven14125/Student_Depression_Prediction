from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the model
try:
    with open('Model/svm_model.pkl', 'rb') as f:
        model = pickle.load(f)
except FileNotFoundError:
    print("Error: Model file not found. Please ensure 'Model/svm_model.pkl' exists.")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return render_template('index.html', prediction_text="Error: Model not loaded.", result_class="result-danger")

    try:
        # Extract features from form in the correct order
        gender = int(request.form['gender'])
        age = int(request.form['age'])
        academic_pressure = float(request.form['academic_pressure'])
        cgpa = float(request.form['cgpa'])
        study_satisfaction = float(request.form['study_satisfaction'])
        sleep_duration = int(request.form['sleep_duration'])
        dietary_habits = int(request.form['dietary_habits'])
        degree = int(request.form['degree'])
        suicidal_thoughts = int(request.form['suicidal_thoughts'])
        work_study_hours = float(request.form['work_study_hours'])
        financial_stress = float(request.form['financial_stress'])
        family_history = int(request.form['family_history'])

        # Create feature array
        features = np.array([[gender, age, academic_pressure, cgpa, study_satisfaction, 
                              sleep_duration, dietary_habits, degree, suicidal_thoughts, 
                              work_study_hours, financial_stress, family_history]])

        # Predict
        prediction = model.predict(features)

        # Return result page
        return render_template('result.html', prediction=prediction[0])

    except Exception as e:
        return render_template('index.html', prediction_text=f"An error occurred: {str(e)}", result_class="result-danger")

if __name__ == "__main__":
    app.run(debug=True)
