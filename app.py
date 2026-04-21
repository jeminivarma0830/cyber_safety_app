import streamlit as st
from url_checker import check_url
from password_checker import check_password
from tips import get_tips

st.title("🔐 Personal Cyber Safety App")

option = st.selectbox("Choose Feature", 
                      ["URL Checker", "Password Checker", "Safety Tips"])

if option == "URL Checker":
    url = st.text_input("Enter URL")
    if st.button("Check"):
        st.write(check_url(url))

elif option == "Password Checker":
    pwd = st.text_input("Enter Password", type="password")
    if st.button("Check"):
        st.write(check_password(pwd))

elif option == "Safety Tips":
    tips = get_tips()
    for tip in tips:
        st.write("👉", tip)