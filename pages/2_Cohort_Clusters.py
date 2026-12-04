"""Cohort segments: who is in each K-Means cluster and how many of them drop out."""
import json
import sys
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dashboard_utils import (  # noqa: E402
    CLASS_COLORS, CLASS_NAMES, CLUSTER_PROFILES_PATH, load_students, sidebar_filters,
)

LABELS_PATH = ROOT / "Unsupervised_Learning" / "outputs" / "cluster_labels_both_algorithms.csv"
PCA_TSNE_PLOT = ROOT / "Unsupervised_Learning" / "plots" / "clusters_pca_tsne.png"

st.set_page_config(page_title="Cohort Clusters", page_icon="🧩", layout="wide")
st.title("🧩 Cohort Segments (K-Means clusters)")
st.caption("Students grouped by similar first-semester profiles, without using the outcome label. "
           "Use the filters on the left to focus on a group.")


@st.cache_data
def load_clustered_students() -> pd.DataFrame:
    """All students with their K-Means cluster number (row order is the same as data.csv)."""
    students = load_students()
    labels = pd.read_csv(LABELS_PATH)
    students = students.reset_index(drop=True)
    students["Cluster"] = labels["kmeans_cluster"].values
    return students


@st.cache_data
def load_profiles() -> dict:
    with open(CLUSTER_PROFILES_PATH, encoding="utf-8") as f:
        return json.load(f)


students = load_clustered_students()
profiles = load_profiles()
names = {int(k): v["name"] for k, v in profiles.items()}
students["Segment"] = students["Cluster"].map(names)

filtered = sidebar_filters(students)
if filtered.empty:
    st.warning("No students match these filters.")
    st.stop()

# ---- KPI cards: one per cluster -------------------------------------------
st.subheader("Segment overview")
summary = (
    filtered.groupby("Segment")
    .agg(Students=("Target", "size"),
         **{"Dropout rate": ("Target", lambda s: (s == "Dropout").mean()),
            "Graduate rate": ("Target", lambda s: (s == "Graduate").mean()),
            "Enrolled rate": ("Target", lambda s: (s == "Enrolled").mean())})
    .reset_index()
    .sort_values("Dropout rate", ascending=False)
)

cards = st.columns(len(summary))
for col, (_, r) in zip(cards, summary.iterrows()):
    col.metric(r["Segment"], f"{int(r['Students']):,} students",
               help="Number of students in this segment after the filters.")
    col.metric("Dropout rate", f"{r['Dropout rate']:.1%}")

# ---- Charts ----------------------------------------------------------------
c1, c2 = st.columns(2)
color_scale = alt.Scale(domain=CLASS_NAMES, range=[CLASS_COLORS[c] for c in CLASS_NAMES])

with c1:
    st.markdown("**Segment size**")
    size_chart = (
        alt.Chart(summary).mark_bar()
        .encode(x=alt.X("Students:Q"),
                y=alt.Y("Segment:N", sort="-x", title=None, axis=alt.Axis(labelLimit=250)),
                tooltip=["Segment", "Students"])
        .properties(height=alt.Step(40))
    )
    st.altair_chart(size_chart, use_container_width=True)

with c2:
    st.markdown("**Outcome mix inside each segment**")
    mix = (filtered.groupby(["Segment", "Target"]).size().rename("Students").reset_index())
    mix["Share"] = mix["Students"] / mix.groupby("Segment")["Students"].transform("sum")
    mix_chart = (
        alt.Chart(mix).mark_bar()
        .encode(x=alt.X("Share:Q", axis=alt.Axis(format="%"), title="Share of segment"),
                y=alt.Y("Segment:N", title=None, axis=alt.Axis(labelLimit=250)),
                color=alt.Color("Target:N", scale=color_scale, legend=alt.Legend(orient="bottom", title="Outcome")),
                tooltip=["Segment", "Target", "Students", alt.Tooltip("Share:Q", format=".1%")])
        .properties(height=alt.Step(40))
    )
    st.altair_chart(mix_chart, use_container_width=True)

# ---- Profiles ----------------------------------------------------------------
st.subheader("Segment profiles")
for cluster_id in sorted(names, key=lambda k: -profiles[str(k)]["dropout_rate"]):
    p = profiles[str(cluster_id)]
    typical = p["typical_student"]
    with st.expander(f"{p['name']}  ({p['students']:,} students, {p['dropout_rate']:.1%} dropout)"):
        st.write(p["description"])
        a, b, c = st.columns(3)
        a.metric("Average age at enrollment", f"{typical['average_age_at_enrollment']:.1f}")
        b.metric("Avg. units enrolled / approved (1st sem)",
                 f"{typical['average_units_enrolled_1st_sem']:.1f} / {typical['average_units_approved_1st_sem']:.1f}")
        c.metric("Tuition up to date", f"{typical['share_with_tuition_up_to_date']:.0%}")
        st.markdown(f"**Suggested support:** {p['suggested_support']}")

# ---- 2D projection from the clustering notebook -------------------------------------
if PCA_TSNE_PLOT.exists():
    st.subheader("How the segments look in 2D")
    st.image(str(PCA_TSNE_PLOT), caption="PCA and t-SNE projections of the K-Means clusters "
                                          "(from Unsupervised_Learning/Phase2_Unsupervised_Learning.ipynb).")

st.info("Clusters describe groups, not individuals. A student's segment alone does not show who will drop out; "
        "use it together with the model prediction. Percentages show associations, not causes.")