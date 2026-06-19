import streamlit as st

from database import (
    get_patients,
    get_patient_by_id,
    update_patient,
    delete_patient
)

from prediction import predict_health

st.title("Update / Delete Patient")

patients = get_patients()

if patients:

    patient_ids = [row[0] for row in patients]

    selected_id = st.selectbox(
        "Select Patient ID",
        patient_ids
    )

    patient = get_patient_by_id(selected_id)

    full_name = st.text_input(
        "Full Name",
        patient[1]
    )

    email = st.text_input(
        "Email",
        patient[3]
    )

    glucose = st.number_input(
        "Glucose",
        value=float(patient[4])
    )

    haemoglobin = st.number_input(
        "Haemoglobin",
        value=float(patient[5])
    )

    cholesterol = st.number_input(
        "Cholesterol",
        value=float(patient[6])
    )

    if st.button("Update"):

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        update_patient(
            selected_id,
            full_name,
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success("Patient Updated")

    if st.button("Delete"):

        delete_patient(selected_id)

        st.success("Patient Deleted")



