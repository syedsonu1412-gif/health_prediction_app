import streamlit as st

st.title("Health Prediction App")
st.write("Streamlit is working!")


import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="sonu",
        database="health_prediction_db"
    )

    print("Connected Successfully!")

    conn.close()

except Exception as e:
    print("Error:", e)