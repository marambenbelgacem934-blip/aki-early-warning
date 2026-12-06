"""Demo dashboard (synthetic data only). Run: streamlit run dashboard/app.py"""
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="AKI early warning (synthetic demo)")
st.warning("SYNTHETIC DATA - demo of the interface, not clinical performance.")
path = Path(__file__).resolve().parents[1] / "outputs" / "predictions_synthetic.csv"
if not path.exists():
    st.info("Run scripts 01 and 02 first.")
    st.stop()
df = pd.read_csv(path)
pid = st.selectbox("Patient", sorted(df.patient_id.unique()))
p = df[df.patient_id == pid].set_index("hour")
st.subheader("Predicted AKI risk over time")
st.line_chart(p["risk"])
st.subheader("Mean arterial pressure and urine output")
st.line_chart(p[["map", "uo_ml_kg_h"]])
st.caption("Next step: add SHAP explanations for the selected hour.")
