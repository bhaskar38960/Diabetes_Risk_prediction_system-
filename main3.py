import streamlit as st
import pandas as pd
import pickle
import base64
import time

# =========================
# LOAD BACKGROUND IMAGE (OPTIONAL)
# =========================
def get_base64(img_path):
    try:
        with open(img_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except:
        return ""

main_bg = get_base64("bg.jpg")

# =========================
# LOAD ML MODEL
# =========================
try:
    model = pickle.load(open("model.pkl", "rb"))
except:
    st.error("❌ model.pkl not found! Run train_model.py first")
    st.stop()

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Diabetes Risk Dashboard",
    page_icon="❤️",
    layout="wide"
)

# =========================
# CSS STYLING (FROM main1)
# =========================
st.markdown(f"""
<style>
.stApp {{
    background-image: url("data:image/jpg;base64,{main_bg}");
    background-size: cover;
}}

.navbar {{
    background: linear-gradient(to right,#2563EB,#4F46E5);
    padding: 1rem;
    border-radius: 14px;
    margin-bottom: 1rem;
}}

.card {{
    background: rgba(255,255,255,0.95);
    padding: 1rem;
    border-radius: 14px;
    margin-bottom: 10px;
    color: #111827;
}}

div[role="radiogroup"] {{
    display: flex;
    justify-content: center;
    gap: 25px;
}}

div[role="radiogroup"] > label {{
    background: white;
    padding: 6px 16px;
    border-radius: 20px;
    font-weight: 600;
    cursor: pointer;
}}

div[role="radiogroup"] > label:hover {{
    background: #E0E7FF;
}}



h1,h2,h3,h4,p {{
    color: #111827 !important;
}}
</style>
""", unsafe_allow_html=True)

# =========================
# SESSION STATE
# =========================
if "predicted" not in st.session_state:
    st.session_state.predicted = False

# =========================
# HEADER
# =========================
st.markdown("""
<div class="navbar">
<h1 style="text-align:center;color:white;">❤️ Diabetes Risk Prediction System</h1>
<p style="text-align:center;color:white;">AI + Healthcare Dashboard</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>
/* Targets the button within the Streamlit app */
div.stButton > button:first-child { Background-color: #2563EB; /* Sets the background color */
    color: red; /* Sets the text color to red */
}
}
</style>
""", unsafe_allow_html=True)

# =========================
# NAVIGATION (main1 style)
# =========================
page = st.radio(
    "",
    ["Home", "Dashboard", "AI Insights", "Healthy Habits", "Diet Plan"],
    horizontal=True
)

st.markdown("---")

# =========================
# HOME PAGE
# =========================
if page == "Home":

    st.subheader("🧑 Patient Details")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        preg = st.slider("Pregnancies", 0, 10, 1)
    with c2:
        glucose = st.slider("Glucose", 50, 200, 100)
    with c3:
        bp = st.slider("Blood Pressure", 40, 130, 80)
    with c4:
        bmi = st.slider("BMI", 15.0, 50.0, 25.0)
    with c5:
        age = st.slider("Age", 18, 80, 30)

    if st.button("🔍 Predict Diabetes Risk" , type="primary"):

        input_data = [[preg, glucose, bp, bmi, age]]

        prediction = model.predict(input_data)[0]
        prob = model.predict_proba(input_data)[0][1]

        risk = "High Risk 🚨" if prediction == 1 else "Low Risk ✅"
        confidence = round(prob * 100, 2)

        st.session_state.predicted = True
        st.session_state.data = [preg, glucose, bp, bmi, age]
        st.session_state.risk = risk
        st.session_state.confidence = confidence

        st.markdown(f"""
        <div class="card">
        <h3>✅ Risk Level: {risk}</h3>
        <h4>📊 Confidence: {confidence}%</h4>
        </div>
        """, unsafe_allow_html=True)

# =========================
# DASHBOARD PAGE
# =========================
elif page == "Dashboard":

    if not st.session_state.predicted:
        st.warning("⚠️ Please predict first")
    else:
        st.subheader("📊 Health Dashboard")

        labels = ["Pregnancies","Glucose","BP","BMI","Age"]
        values = st.session_state.data

        df = pd.DataFrame({"Feature": labels, "Value": values})

        st.bar_chart(df.set_index("Feature"))

        # Line Chart
        risk_df = pd.DataFrame({
            "Feature": labels,
            "Impact": values
        })

        st.line_chart(risk_df.set_index("Feature"))

# =========================
# AI INSIGHTS PAGE
# =========================
elif page == "AI Insights":

    if not st.session_state.predicted:
        st.warning("⚠️ Please predict first")
    else:
        st.subheader("🧠 AI Health Insights")

        preg, glucose, bp, bmi, age = st.session_state.data

        insights = []

        if glucose > 140:
            insights.append("⚠️ High glucose level detected")

        if bmi > 30:
            insights.append("⚠️ Obesity risk (high BMI)")

        if bp > 90:
            insights.append("⚠️ High blood pressure")

        if age > 45:
            insights.append("⚠️ Age increases risk")

        if not insights:
            insights.append("✅ All parameters look normal")

        for i in insights:
            st.markdown(f"<div class='card'>{i}</div>", unsafe_allow_html=True)

# =========================
# HEALTHY HABITS
# =========================
elif page == "Healthy Habits":

    st.subheader("🏃 Healthy Habits")

    habits = [
        "🚶 Walk daily",
        "💧 Drink water",
        "🏋️ Exercise",
        "🛌 Sleep well",
        "🚭 Avoid smoking"
    ]

    for h in habits:
        st.markdown(f"<div class='card'>{h}</div>", unsafe_allow_html=True)

# =========================
# DIET PLAN
# =========================
elif page == "Diet Plan":

    st.subheader("🥗 Diet Plan")

    diet = {
        "Breakfast": "Oats, eggs",
        "Lunch": "Brown rice, veggies",
        "Dinner": "Light food",
        "Avoid": "Sugar & junk food"
    }

    for k,v in diet.items():
        st.markdown(f"<div class='card'><b>{k}:</b> {v}</div>", unsafe_allow_html=True)

# =========================
# FOOTER
# =========================
st.markdown("---")
st.markdown("<center><b>ML Healthcare Project | Streamlit App</b></center>", unsafe_allow_html=True)