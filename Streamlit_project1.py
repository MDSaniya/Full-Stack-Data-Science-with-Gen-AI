import streamlit as st
#add a title to your app
st.title("My First Streamlit App Created by MD.SANIYA")
#add some text
st.write("Welcome! This app calculates the square of a number")
# create an interactive slider
st.header("Select a Number")
number = st.slider("pick a number", 0,100,25)# min,max,default
# calculate and display the result
st.subheader("Result")
squared_number = number * number
st.write(f"The square of **{number}** is **{squared_number}**.")