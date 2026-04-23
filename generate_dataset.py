import pandas as pd
import numpy as np
import random

data = []

for _ in range(400):

    attendance = random.randint(50, 100)
    internal_marks = random.randint(40, 100)
    gpa = round(random.uniform(5.0, 9.5), 2)
    backlogs = random.randint(0, 3)

    risk_score = 0

    # Attendance impact
    if attendance < 60:
        risk_score += 1.5
    elif attendance < 70:
        risk_score += 1

    # Internal marks impact
    if internal_marks < 50:
        risk_score += 1

    # GPA impact
    if gpa < 6:
        risk_score += 1.5
    elif gpa < 7:
        risk_score += 1

    # Backlogs impact
    if backlogs >= 2:
        risk_score += 2
    elif backlogs == 1:
        risk_score += 1

    # Final label
    dropout = 1 if risk_score >= 3 else 0

    data.append([attendance, internal_marks, gpa, backlogs, dropout])

df = pd.DataFrame(data, columns=[
    "attendance",
    "internal_marks",
    "gpa",
    "backlogs",
    "dropout"
])

df.to_csv("data/student_dropout_dataset_FINAL.csv", index=False)

print("Dataset regenerated successfully.")