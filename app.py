import streamlit as st

st.title("My First Streamlit App")

money = st.number_input("Enter money:")

if money >= 10:
    st.write("I have a choco bar")
else:
    st.write("Not enough money")