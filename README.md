<img width="1440" height="900" alt="Screenshot 2026-04-23 at 4 48 25 PM" src="https://github.com/user-attachments/assets/f1d9967b-5313-4fc6-bf98-a608b3cea8a6" />#  Student Performance Dropout Risk Dashboard

#  Student Performance Dropout Risk Dashboard

## Overview
The Student Performance Dropout Risk Dashboard is a data science project designed to identify students who are at risk of dropping out. By leveraging machine learning techniques, the system analyzes academic performance, attendance, and engagement data to predict dropout probability.

This project helps educational institutions take early intervention measures and improve student retention.

---

## Objectives
- Predict student dropout risk using machine learning  
- Analyze key factors affecting student performance  
- Provide actionable insights through a dashboard  
- Support data-driven decision making in education  

---

## Features
- Data preprocessing and feature engineering  
- Machine Learning model (Logistic Regression)  
- Predicts dropout probability (High / Low risk)  
- Interactive dashboard for visualization  
- Real-time prediction capability  

---

## Tech Stack
- Python  
- Pandas, NumPy, Scikit-learn  
- Logistic Regression  
- Matplotlib / Seaborn  
- Flask / Streamlit  

---

## Dataset
The dataset includes:
- Attendance percentage  
- Academic scores  
- Study hours  
- Participation level  
- Demographic details  

Data is preprocessed and normalized using **StandardScaler**.

---

## Model Details
- Algorithm: Logistic Regression  
- Binary classification (Dropout / No Dropout)  
- Feature scaling using StandardScaler  
- Outputs dropout probability  

---

## Project Structure

PROJECT/
│── app.py
│── train_model.py
│── generate_dataset.py
│── data/
│── model/
│── assets/
│── README.md

---

## How to Run
bash
git clone https://github.com/Tharakreddy-11/Student-Performance-Dropout-Risk-Dashboard.git
cd Student-Performance-Dropout-Risk-Dashboard
pip install -r requirements.txt
python app.py

Results & Insights

Identifies students with high dropout risk
Highlights key contributing factors
Enables proactive intervention

##  Dashboard Preview

###  Home Page
![Home](https://github.com/user-attachments/assets/cd4df792-beea-4a74-ab7e-533262fb4c91)

###  Analysis View
![Analysis](https://github.com/user-attachments/assets/c1bb71ed-69d2-4af1-b0b5-f149828b02c6)

###  Prediction Output
![Prediction](https://github.com/user-attachments/assets/399ddefc-a350-4bd5-b94a-b8e2531eb70e)

Future Improvements

Implement advanced models (Random Forest, XGBoost)
Improve dashboard UI/UX
Deploy on cloud platforms (AWS / Streamlit Cloud)
Integrate real-time student data

Note

This project is developed for academic and learning purposes to demonstrate the application of machine learning in real-world educational analytics.git add README.md
