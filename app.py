import streamlit as st
import pandas as pd

st.title("bike watch")
st.header("Welcome to HomePage")
st.subheader("This is a website to showcase different bikes")
st.write("\n")
st.write("\n")
st.write("\n")
st.write("\n")
st.write("\n")

#with st.container():
#    st.subheader("royal enfild")
#    st.image("artifacts\images\c:\Users\admin\Downloads\Royal-Enfield-Meteor-350-Supernova-Black-1758103540793.webp")
#    st.subheader("sport bikes")
#    st.image("artifacts\images\c:\Users\admin\Downloads\sports bike.avif")
#    st.subheader("xplus bikes")
#    st.image("artifacts\images\c:\Users\admin\Downloads\xplus bike.jpg")

col1, col2, col3 = st.columns([2, 2, 2],gap="medium",vertical_alignment='center',border=True)
col1.subheader("royal enfild")
col1.image("artifacts/images/c:\Users\admin\Downloads\Royal-Enfield-Meteor-350-Supernova-Black-1758103540793.webp")
col2.subheader("sport bikes")
col2.image("artifacts/images/c:\Users\admin\Downloads\sports bike.avif")
col3.subheader("xplus bikes")
col3.image("artifacts/images/c:\Users\admin\Downloads\xplus bike.jpg")  
st.selectbox("Pick one", ["None","royal enfild", "sport bikes","xplus bikes"],placeholder="None")

price = st.slider("Enter Your Budget", min_value=1000000, max_value=10000000,step=1000000,value=500000)
st.write(f"Your Selected Budget is :- {price}")
st.text_input("Enter coustomer name")
st.text_input("Enter customer contact no")
st.text_input("Enter customer Email Id")
st.text_area("Enter your full address",placeholder="none")
if st.button("Submit"):
    st.switch_page('pages/form_feedback.py')

 