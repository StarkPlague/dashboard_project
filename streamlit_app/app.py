import os
import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

# Config DB dari environment variable
DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "credit_churn_db")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASS = os.getenv("DB_PASS", "admin123")

# Koneksi
engine = create_engine(
    "postgresql+psycopg2://admin:admin123@db:5432/credit_churn_db"
)


st.title("📊 Dashboard CSV ke PostgreSQL")

# Cek data dari DB
try:
    df = pd.read_sql("SELECT * FROM client_data", engine)
    st.write("Data dari PostgreSQL:")
    st.dataframe(df)

    st.bar_chart(df, x = "label", y="usia", stack=False)

except Exception as e:
    st.error(f"Belum ada tabel dataset di PostgreSQL. Error: {e}")


    
