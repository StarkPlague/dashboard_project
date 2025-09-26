import streamlit as st
import pandas as pd

df = pd.read_csv("D:\College_Stuff\Porto\Python\dashboard_project\data\Credit Card Churn - Dataset.csv")

df = df.drop(columns=['client_id'])

featuresGlob = list(df.columns)

x_features = st.selectbox(
    "X:",
    (featuresGlob)
)

y_features = st.selectbox(
    "Y:",
    (featuresGlob)
)

col1, col2 = st.columns(2)

with col1:
    st.bar_chart(df, x=x_features, y=y_features, stack=True)
with col2:
    st.bar_chart(df, x=x_features, y=y_features, stack=True)

#INFO TOTAL NASABAH
total_nasabah, col = df.shape

#INFO CHURN VS NO CHURN
churnLabel = df['label'].value_counts()
churn_counts = df['label'].value_counts().to_dict()

total_churn = churn_counts.get(1, 0)   # 1 = churn
total_no_churn = churn_counts.get(0, 0)  # 0 = tidak churn
total_all = total_churn + total_no_churn

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label = "Total Nasabah", value=total_nasabah, border=True)

with col2:
    st.metric(label="Total Churn", value=total_churn, delta=f"{(total_churn/total_all)*100:.1f}%",border=True)

with col3:
    st.metric(label="Total No Churn", value=total_no_churn, delta=f"{(total_no_churn/total_all)*100:.1f}%", border=True)


#Penghasilan Tahunan
penghasilanTahunan = df['penghasilan_tahunan'].value_counts().reset_index()
penghasilanTahunan.columns = ['penghasilan_tahunan', 'count']

with st.container(border=True):
    st.subheader("Penghasilan Tahunan")

    # bikin 3 kolom per baris
    cols = st.columns(3)

    for idx, row in penghasilanTahunan.iterrows():
        col = cols[idx % 3]  # biar otomatis ngisi kolom kanan
        with col:
            st.metric(label=row["penghasilan_tahunan"], value=row["count"], border=True)