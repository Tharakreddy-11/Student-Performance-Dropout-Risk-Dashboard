import streamlit as st
import joblib
import numpy as np
import time

# ===== PAGE CONFIG =====
st.set_page_config(
    page_title="LPU Academic Risk Portal",
    layout="wide"
)

# ===== LOAD MODEL =====
model = joblib.load("model/logistic_model.pkl")
scaler = joblib.load("model/scaler.pkl")

# ===== FORCE WHITE BACKGROUND + FIX SIDEBAR =====
st.markdown("""
<style>

[data-testid="stAppViewContainer"] {
    background-color: #f5f6f8;
}

section[data-testid="stSidebar"] {
    background-color: #F28C28;
    color: white;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

body {
    background-color: #f5f6f8;
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 8px;
    border: 1px solid #e2e2e2;
}

.section-title {
    background-color: #F28C28;
    color: white;
    padding: 10px;
    border-radius: 6px;
    font-weight: 600;
    margin-bottom: 15px;
}

.footer {
    text-align: center;
    margin-top: 40px;
    font-size: 13px;
    color: #555;
}

</style>
""", unsafe_allow_html=True)

# ===== SIDEBAR =====
with st.sidebar:

    st.markdown("<br>", unsafe_allow_html=True)
    st.image("assets/lpu_logo.png", width=200)

    st.markdown(
        """
        <div style='font-weight:600; font-size:16px; margin-top:10px;'>
        University Management System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<hr style='border:1px solid white;'>", unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        ["Dashboard", "About System"]
    )

    st.markdown("<hr style='border:1px solid white;'>", unsafe_allow_html=True)

    st.markdown(
        """
        <div style='font-size:14px; margin-top:10px;'>
        Lovely Professional University<br>
        Department of Computer Science
        </div>
        """,
        unsafe_allow_html=True
    )

# ===== MAIN CONTENT =====
if page == "Dashboard":

    st.title("Academic Risk Dashboard")

    st.markdown("<div class='section-title'>Student Academic Inputs</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        attendance = st.slider("Attendance (%)", 0, 100, 75)
        internal_marks = st.slider("Internal Marks", 0, 100, 60)
        sgpa = st.slider("Last Semester SGPA", 0.0, 10.0, 7.0)
        backlogs = st.slider("Active Backlogs", 0, 10, 0)

        predict = st.button("Analyze Risk")

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.subheader("System Overview")

        st.write("""
        This system evaluates academic performance based on:
        - Attendance percentage
        - Internal assessment scores
        - Previous semester SGPA
        - Active subject backlogs

        The objective is to provide early academic risk alerts.
        """)

        st.markdown("</div>", unsafe_allow_html=True)

    # ===== RESULT =====
    if predict:

        input_data = np.array([[attendance, internal_marks, sgpa, backlogs]])
        input_scaled = scaler.transform(input_data)
        probability = model.predict_proba(input_scaled)[0][1]

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'>Risk Assessment Result</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)

        progress = st.progress(0)
        for i in range(int(probability * 100)):
            time.sleep(0.005)
            progress.progress(i + 1)

        if probability < 0.30:
            st.success(f"Low Risk | Probability: {probability:.2f}")
        elif probability < 0.55:
            st.warning(f"Moderate Risk | Probability: {probability:.2f}")
        elif probability < 0.75:
            st.error(f"High Risk | Probability: {probability:.2f}")
        else:
            st.error(f"Critical Risk | Probability: {probability:.2f}")

        # ===== RISK EXPLANATION =====
        reasons = []

        if attendance < 70:
            reasons.append("Attendance below recommended level")

        if internal_marks < 55:
            reasons.append("Internal assessment performance is low")

        if sgpa < 6.5:
            reasons.append("Previous semester GPA is relatively low")

        if backlogs >= 1:
            reasons.append("Active subject backlogs detected")

        if len(reasons) == 0:
            reasons.append("All academic indicators are within healthy range")

        st.subheader("Risk Explanation")

        for r in reasons:
            st.write("•", r)

        # ===== RECOMMENDATIONS =====
        recommendations = []

        if attendance < 70:
            recommendations.append("Improve attendance to at least 75%")

        if internal_marks < 55:
            recommendations.append("Attend remedial classes or academic support sessions")

        if sgpa < 6.5:
            recommendations.append("Focus on strengthening core subject understanding")

        if backlogs >= 1:
            recommendations.append("Prioritize clearing pending backlogs")

        if len(recommendations) == 0:
            recommendations.append("Maintain current academic performance")

        st.subheader("Recommended Actions")

        for rec in recommendations:
            st.write("•", rec)

        st.markdown("</div>", unsafe_allow_html=True)

elif page == "About System":

    st.title("About Academic Risk Portal")

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.write("""
    This portal is developed as part of a final-year engineering project.

    It uses Logistic Regression to predict academic risk probability
    based on structured academic indicators.

    Designed for institutional academic analytics and early intervention.
    """)

    st.markdown("</div>", unsafe_allow_html=True)

# ===== FOOTER =====
st.markdown("""
<div class="footer">
Academic Risk Intelligence Portal | Developed by Tharak Reddy<br>
Lovely Professional University | Department of Computer Science | 2026
</div>
""", unsafe_allow_html=True)