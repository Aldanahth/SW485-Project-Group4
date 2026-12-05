"""At-risk students list + AI advising briefing for the selected student."""
import json
import os
import sys
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "Generative_AI"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from dashboard_utils import (  # noqa: E402
    CLASS_NAMES, CLUSTER_MODEL_PATH, CLUSTER_PROFILES_PATH, DATA_PATH, RISK_THRESHOLD,
    get_pipeline, load_scored_test_students, sidebar_filters,
)
from Supervised_Learning.rf_pipeline_utils import get_key_drivers, load_raw_data  # noqa: E402
from genai_utils import generate_briefing  # noqa: E402

# Only these fields are ever sent to the language model. Sensitive or irrelevant fields
# (debtor status, special educational needs, age, nationality, parents' data, the Target
# label, 2nd-semester columns, ...) are never included.
ALLOWED_STUDENT_FIELDS = [
    "Curricular units 1st sem (enrolled)",
    "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (evaluations)",
    "Curricular units 1st sem (grade)",
    "Curricular units 1st sem (credited)",
    "Tuition fees up to date",
    "Scholarship holder",
    "academic_progress",
]
YES_NO_FIELDS = ("Tuition fees up to date", "Scholarship holder")

TEMPLATE_CHOICES = {
    "Advisor briefing (recommended)": "advisor",
    "Student outreach (draft for advisor review)": "student",
}

st.set_page_config(page_title="AI Advising Briefings", page_icon="🧠", layout="wide")
st.title("🧠 AI Advising Briefings")

# On Streamlit Cloud the key lives in Secrets; locally it comes from .env.
if not os.getenv("GROQ_API_KEY"):
    try:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
    except Exception:
        pass


@st.cache_resource
def load_cluster_assets():
    """K-Means cluster model and the written profile of each cluster."""
    model = joblib.load(CLUSTER_MODEL_PATH)
    with open(CLUSTER_PROFILES_PATH, encoding="utf-8") as f:
        profiles = json.load(f)
    return model, profiles


@st.cache_data
def raw_columns():
    return [c for c in load_raw_data(DATA_PATH).columns if c != "Target"]


def safe_student_info(row):
    """Keep only the allowed fields, with yes/no codes written as words."""
    enrolled = row["Curricular units 1st sem (enrolled)"]
    values = row.to_dict()
    values["academic_progress"] = (
        round(float(row["Curricular units 1st sem (approved)"]) / float(enrolled), 2) if enrolled else 0
    )
    info = {}
    for field in ALLOWED_STUDENT_FIELDS:
        value = values[field]
        info[field] = ("Yes" if value == 1 else "No") if field in YES_NO_FIELDS else value
    return info


students = sidebar_filters(load_scored_test_students())
at_risk = students[students["At risk"]].sort_values("P(Dropout)", ascending=False)

st.subheader(f"Students at risk ({len(at_risk)})")
st.caption(f"Test-set students with predicted Dropout probability ≥ {RISK_THRESHOLD:.0%}, highest risk first.")

table = at_risk[["Course name", "Age at enrollment", "Tuition up to date", "Scholarship",
                 "Curricular units 1st sem (approved)", "Curricular units 1st sem (grade)", "P(Dropout)"]]
table = table.rename(columns={
    "Curricular units 1st sem (approved)": "Units approved",
    "Curricular units 1st sem (grade)": "1st sem grade",
    "P(Dropout)": "Dropout risk",
})
table["Dropout risk"] = table["Dropout risk"] * 100
table.index.name = "Student ID"
st.dataframe(table, use_container_width=True, column_config={
    "Dropout risk": st.column_config.ProgressColumn(format="%.0f%%", min_value=0, max_value=100),
})

if at_risk.empty:
    st.stop()

# ---- Briefing for one student ---------------------------------------------
st.subheader("Generate a briefing")
sid = st.selectbox("Student ID", at_risk.index)
template_label = st.radio("Type of text", list(TEMPLATE_CHOICES), horizontal=True)
template = TEMPLATE_CHOICES[template_label]
row = at_risk.loc[sid]
probs = {name: float(row[f"P({name})"]) for name in CLASS_NAMES}

# Call the API only on click, and keep the result so it survives reruns.
if "briefings" not in st.session_state:
    st.session_state.briefings = {}
key = (sid, template)

if st.button("Generate briefing", type="primary"):
    try:
        info = safe_student_info(row)

        # Top 5 model drivers, only those on the allow-list, with this student's own value
        drivers = get_key_drivers(get_pipeline(), top_n=5)
        top_features = {name: info[name] for name in drivers.index if name in info}

        # The student's cluster and its written profile
        cluster_model, profiles = load_cluster_assets()
        cluster_id = int(cluster_model.predict(pd.DataFrame([row[raw_columns()]]))[0])
        cluster_profile = profiles.get(str(cluster_id))

        with st.spinner("Writing briefing..."):
            st.session_state.briefings[key] = generate_briefing(
                student=info,
                prediction=row["Predicted"],
                probs=probs,
                top_features=top_features,
                cluster_profile=cluster_profile,
                template=template,
            )
    except Exception as error:  # API key missing, network or rate-limit problem, missing model file
        st.error(
            "The briefing could not be generated. "
            "Please try again later or contact the application administrator.")

if key in st.session_state.briefings:
    st.markdown(st.session_state.briefings[key])
    if template == "student":
        st.warning("Draft for the advisor only. Review and edit it before sending anything to a student.")
    st.caption("AI-generated. An advisor should review it before acting on it.")
