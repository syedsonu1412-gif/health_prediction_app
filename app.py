import streamlit as st
from datetime import date
import sqlite3
import re
import pandas as pd

# -----------------------------
# Database Setup
# -----------------------------
conn = sqlite3.connect("patients.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT,
    dob TEXT,
    email TEXT,
    glucose REAL,
    haemoglobin REAL,
    cholesterol REAL,
    remarks TEXT
)
""")
conn.commit()

##--------------------------------------
import streamlit as st

st.set_page_config(
    page_title="Health Prediction Application",
    page_icon="🏥"
)

st.title("🏥 Health Prediction Application")

st.write("""
Use the menu on the left side to:

✅ Add Patient

✅ View Patients

✅ Update/Delete Patients
""")

# -----------------------------
# Validation Functions
# -----------------------------
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

# -----------------------------
# Prediction Function
# -----------------------------
def predict_health(glucose, haemoglobin, cholesterol):

    if glucose > 140:
        return "Possible Diabetes Risk"

    elif cholesterol > 240:
        return "High Cholesterol Risk"

    elif haemoglobin < 12:
        return "Possible Anemia"

    else:
        return "Values Appear Normal"

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Health Prediction App")

st.title("🏥 Health Prediction Application")

menu = st.sidebar.selectbox(
    "Select Operation",
    ["Create", "Read", "Update", "Delete"]
)

# -----------------------------
# CREATE
# -----------------------------
if menu == "Create":

    st.header("Add Patient")

    name = st.text_input("Full Name")
    dob = st.date_input("Date of Birth")
    email = st.text_input("Email Address")

    glucose = st.number_input("Glucose", min_value=0.0)
    haemoglobin = st.number_input("Haemoglobin", min_value=0.0)
    cholesterol = st.number_input("Cholesterol", min_value=0.0)

    if st.button("Save Record"):

        if not validate_email(email):
            st.error("Invalid Email Address")

        elif dob > date.today():
            st.error("Date of Birth cannot be in future")

        else:

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            cursor.execute("""
            INSERT INTO patients
            (
                full_name,
                dob,
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            ))

            conn.commit()

            st.success("Patient Record Saved")
            st.info(f"AI Prediction: {remarks}")

# -----------------------------
# READ
# -----------------------------


elif menu == "Read":

    st.header("Patient Records")

    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()

    if data:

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

    else:
        st.warning("No patient records found.")
# -----------------------------
# UPDATE
# -----------------------------
elif menu == "Update":

    st.header("Update Patient")

    cursor.execute("SELECT id, full_name FROM patients")
    records = cursor.fetchall()

    if records:

        patient_dict = {f"{r[0]} - {r[1]}": r[0] for r in records}

        selected = st.selectbox("Select Patient", list(patient_dict.keys()))

        patient_id = patient_dict[selected]
        cursor.execute(
    "SELECT * FROM patients WHERE id=?",
    (patient_id,)
)
        patient = cursor.fetchone()

        if patient:

            name = st.text_input("Full Name", patient[1])
            email = st.text_input("Email", patient[3])

            glucose = st.number_input(
                "Glucose",
                value=float(patient[4] if patient[4] is not None else 0)
            )

            haemoglobin = st.number_input(
                "Haemoglobin",
                value=float(patient[5] if patient[5] is not None else 0)
            )

            cholesterol = st.number_input(
                "Cholesterol",
                value=float(patient[6] if patient[6] is not None else 0)
            )

            if st.button("Update", key=f"update_{patient_id}"):

                remarks = predict_health(
                    glucose,
                    haemoglobin,
                    cholesterol
                )

                cursor.execute("""
                    UPDATE patients
                    SET full_name=?,
                        email=?,
                        glucose=?,
                        haemoglobin=?,
                        cholesterol=?,
                        remarks=?
                    WHERE id=?
                """, (
                    name,
                    email,
                    glucose,
                    haemoglobin,
                    cholesterol,
                    remarks,
                    patient_id
                ))

                conn.commit()

                st.success("Record Updated Successfully")
                st.rerun()
# -----------------------------
# DELETE
# -----------------------------
# -----------------------------
# DELETE
# -----------------------------
elif menu == "Delete":

    st.header("Delete Patient")

    cursor.execute("SELECT id, full_name FROM patients")
    records = cursor.fetchall()

    if records:

        patient_dict = {
            f"{r[0]} - {r[1]}": r[0]
            for r in records
        }

        selected = st.selectbox(
            "Select Patient",
            list(patient_dict.keys())
        )

        patient_id = patient_dict[selected]

        # 🔐 Safety confirmation
        confirm = st.checkbox("Are you sure you want to delete this patient?")

        if st.button("Delete Record", key=f"delete_{patient_id}"):

            if confirm:

                cursor.execute(
                    "DELETE FROM patients WHERE id=?",
                    (patient_id,)
                )

                conn.commit()

                st.success("Record Deleted Successfully")
                st.rerun()

            else:
                st.warning("Please confirm before deleting")