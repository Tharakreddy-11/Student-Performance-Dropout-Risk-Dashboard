import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# Load the dataset
data = pd.read_csv("data/student_dropout_dataset_FINAL.csv")

# ===== 3. Basic EDA (text) =====

print("\nShape:", data.shape)
print("\nDropout distribution:")
print(data["dropout"].value_counts())

# ===== 4. (Optional) EDA Plots =====
sns.set(style="whitegrid")

plt.figure(figsize=(6,4))
sns.boxplot(x="dropout", y="attendance", data=data)
plt.title("Attendance vs Dropout")
plt.show()

plt.figure(figsize=(6,4))
sns.boxplot(x="dropout", y="gpa", data=data)
plt.title("GPA vs Dropout")
plt.show()

# ===== 5. Model Training =====
X = data[["attendance", "internal_marks", "gpa", "backlogs"]]
y = data["dropout"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression(max_iter=1000)
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

print("Model Coefficients:")
print(model.coef_)
print("Intercept:")
print(model.intercept_)

# ===== 6. Save Model =====
joblib.dump(model, "model/logistic_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")

print("\nModel and scaler saved successfully.")