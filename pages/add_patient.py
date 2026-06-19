import streamlit as st

from database import add_patient
from prediction import predict_health
from validation import validate_email

st.title("Add Patient")

full_name = st.text_input("Full Name")

dob = st.date_input("Date of Birth")

email = st.text_input("Email")

glucose = st.number_input("Glucose")

haemoglobin = st.number_input("Haemoglobin")

cholesterol = st.number_input("Cholesterol")

if st.button("Save"):

    if not validate_email(email):
        st.error("Invalid Email")

    else:

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        add_patient(
            full_name,
            dob,
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success("Patient Added Successfully")

        st.write("Prediction:", remarks)