import streamlit as st
import pandas as pd

from database import get_patients

st.title("View Patients")

data = get_patients()

df = pd.DataFrame(
    data,
    columns=[
        "ID",
        "Full Name",
        "DOB",
        "Email",
        "Glucose",
        "Haemoglobin",
        "Cholesterol",
        "Remarks"
    ]
)

st.dataframe(df, use_container_width=True)