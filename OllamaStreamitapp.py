import streamlit as st
from ollama import Client

# Create client instance (VERY IMP)
client = Client(host="http://localhost:11434")

st.set_page_config( #frontend page title and title displayed in center
    page_title = "Custom LLM model by Saniya - Ollama",
    layout="centered"
)

st.title("MD.Saniya - Ollama App")

prompt = st.text_area("Enter your prompt:",height = 200) #prompt box

if st.button("Generate Response"): # button created
    if prompt.strip() == "deepseek-r1:1.5b":
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Thinking...."): #after the prompt entered thinking will display 
            response = client.chat(
                model="deepseek-r1:1.5b",#model can change
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            st.success("Response Generated!")
            st.write(response["message"]["content"])