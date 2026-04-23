#  Student Performance Dropout Risk Dashboard

## Overview
The **Student Performance Dropout Risk Dashboard** is a data science project designed to identify students who are at risk of dropping out. By leveraging machine learning techniques, the system analyzes academic performance, attendance, and engagement data to predict dropout probability.

This project helps educational institutions take **early intervention measures** and improve student retention.

---

##  Objectives
- Predict student dropout risk using machine learning
- Analyze key factors affecting student performance
- Provide actionable insights through a dashboard
- Support data-driven decision making in education

---

## Features
- 📊 Data preprocessing and feature engineering
- 🤖 Machine Learning model (Logistic Regression)
- 📈 Predicts dropout probability (High / Low risk)
- 🖥️ Interactive dashboard for visualization
- ⚡ Real-time prediction based on input data

---

## Tech Stack
- **Programming Language:** Python  
- **Libraries:** Pandas, NumPy, Scikit-learn  
- **Model:** Logistic Regression  
- **Visualization:** Matplotlib / Seaborn  
- **Deployment/UI:** (Flask / Streamlit based on app.py)

---

##  Dataset
The dataset contains student-related information such as:
- Attendance percentage  
- Academic scores  
- Study hours  
- Participation level  
- Demographic details  

The data is preprocessed and normalized using **StandardScaler** before feeding into the model.

---

##  Model Details
- **Algorithm Used:** Logistic Regression  
- **Why Logistic Regression?**
  - Suitable for binary classification (Dropout / No Dropout)
  - Simple and interpretable
- **Preprocessing:**
  - Handling missing values  
  - Feature scaling using StandardScaler  
- **Output:**
  - Probability score indicating dropout risk  

---

##  Project Structure
PROJECT/
│── app.py # Main application (dashboard)
│── train_model.py # Model training script
│── generate_dataset.py # Dataset generation script
│── data/ # Dataset files
│── model/ # Saved model and scaler
│── assets/ # Images / logos
│── README.md # Project documentation


---

## ▶️ How to Run the Project

### 1. Clone the repository
```bash
git clone https://github.com/Tharakreddy-11/Student-Performance-Dropout-Risk-Dashboard.git
cd Student-Performance-Dropout-Risk-Dashboard

2. Install dependencies
pip install -r requirements.txt

3. Run the application
python app.py

Results & Insights

Identifies students with high dropout risk
Highlights key contributing factors (attendance, performance, engagement)
Helps institutions take proactive actions

Future Improvements

Implement advanced models (Random Forest, XGBoost)
Improve dashboard UI/UX
Deploy on cloud platforms (AWS / Streamlit Cloud)
Integrate real-time student data

Note

This project is developed for academic and learning purposes to demonstrate the application of machine learning in real-world educational analytics.git add README.md