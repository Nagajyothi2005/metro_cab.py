import streamlit as st
st.title("login page")
username=st.text_input("UserName")
password=st.text_input("Password",type="password")
if st.button("Signin"):
    if username=="admin" and password=="123":
        st.success("Login Done!")
        st.balloons()
    else:
        st.error("Invalid")