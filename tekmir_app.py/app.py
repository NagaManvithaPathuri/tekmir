import streamlit as st
import pandas as pd
import numpy as np
import random

# Page config
st.set_page_config(page_title="Tekmir MAP Case Scoring Demo", layout="wide")

# Sample dummy case data
sample_cases = [
    {
        "Case ID": "CASE001",
        "Age": 57,
        "Injury": "Cardiotoxicity",
        "Medical Evidence": True,
        "Jurisdiction Risk": "Medium"
    },
    {
        "Case ID": "CASE002",
        "Age": 42,
        "Injury": "Hair Loss",
        "Medical Evidence": False,
        "Jurisdiction Risk": "High"
    },
    {
        "Case ID": "CASE003",
        "Age": 66,
        "Injury": "Liver Toxicity",
        "Medical Evidence": True,
        "Jurisdiction Risk": "Low"
    }
]

injury_weights = {
    "Cardiotoxicity": 10,
    "Hair Loss": 0,
    "Liver Toxicity": 10
}

jurisdiction_penalty = {
    "High": -10,
    "Medium": 0,
    "Low": 5
}

# --- Sidebar Input ---
st.sidebar.header("🔍 Select a Case")
selected_id = st.sidebar.selectbox("Case ID", [c["Case ID"] for c in sample_cases])
selected_case = next(c for c in sample_cases if c["Case ID"] == selected_id)

st.sidebar.subheader("⚙️ What-if Controls")
toggle_proof = st.sidebar.checkbox("Add Missing Medical Evidence")
if toggle_proof:
    selected_case["Medical Evidence"] = True

# --- Scoring Logic ---
def calculate_score(case):
    base = 50
    base += case["Age"] * 0.2
    base += 20 if case["Medical Evidence"] else 0
    base += injury_weights.get(case["Injury"], 0)
    base += jurisdiction_penalty.get(case["Jurisdiction Risk"], 0)
    return int(min(100, base))

score = calculate_score(selected_case)

# --- Labels
def label(score):
    if score >= 80: return "✅ High Potential"
    elif score >= 60: return "⚠️ Moderate"
    else: return "❌ Low"

# --- Layout
st.title("🧠 Tekmir MAP Case Scoring Demo")

col1, col2 = st.columns([1, 2])
with col1:
    st.markdown("### 📄 Case Details")
    st.json(selected_case)

with col2:
    st.markdown("### 📈 Scoring Output")
    st.metric(label="Predicted Case Score", value=f"{score}/100")
    st.write(f"**Interpretation:** {label(score)}")

    st.markdown("#### Factor Breakdown:")
    st.write({
        "Medical Evidence": "✔️" if selected_case["Medical Evidence"] else "❌",
        "Injury": selected_case["Injury"],
        "Jurisdiction Risk": selected_case["Jurisdiction Risk"]
    })

# --- Simulated Portfolio Analytics
st.markdown("---")
st.markdown("## 📊 Portfolio-Level Scoring Distribution")

simulated_scores = np.random.randint(35, 95, size=50)
df_scores = pd.DataFrame(simulated_scores, columns=["Score"])
st.bar_chart(df_scores)
