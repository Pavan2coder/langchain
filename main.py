import langchain_helper as lch
import streamlit as st
st.title("Pet Name Generator")
user_pet_type= st.sidebar.selectbox("Select your pet type", ["dog", "cat", "cow", "rabbit"])
if user_pet_type=="cow":
    pet_color= st.sidebar.text_area(label="What is the color of your cow?",
    max_chars=15)
if user_pet_type=="cat":
    pet_color= st.sidebar.text_area(label="What is the color of your cat?",
    max_chars=15)
if user_pet_type=="dog":
    pet_color= st.sidebar.text_area(label="What is the color of your dog?",
    max_chars=15)
if user_pet_type=="rabbit":
    pet_color= st.sidebar.text_area(label="What is the color of your rabbit?",
    max_chars=15)
if pet_color:
    response = lch.generate_pet_name(user_pet_type, pet_color)
    st.text(response["pet_name"])
