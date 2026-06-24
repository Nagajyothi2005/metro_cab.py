import streamlit as st
import pandas as pd
st.title("exam room finder")
df=pd.read_excel("C:\Users\anush\OneDrive\Documents\students.xlsx")
rool_no = st.text_input("Roll No : ")
if st.button("Find Room"):
    student = df[df["Roll No"].astype(str).str.upper() == roll no.upper()]