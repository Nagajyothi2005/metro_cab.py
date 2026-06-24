import streamlit as st
import pandas as pd
st.title("Exam Room Finder")
#loading excel file
df=pd.read_excel("C:\\Users\\knaga\\OneDrive\\python_class\\python_applications\\ExamSchedule.xlsx")
roll_no=st.text_input("Roll Number")
if st.button("Find Room"):
    student=df[df["Roll_No"].astype(str).str.upper()==roll_no.upper()]
    if not student.empty:
        st.success("Exam Details Found")
        st.write("Student Details")
        st.write(f"Name :{student.iloc[0]['Student_Name']}")
        st.write(f"Roll No :{student.iloc[0]['Roll_No']}")
        st.write(f"Exam Date :{student.iloc[0]['Exam_Date']}")
        st.write(f"Room No :{student.iloc[0]['Room_No']}")
        st.write(f"Building:{student.iloc[0]['Building']}")
    else:
        st.error("Roll no not found")
        
                