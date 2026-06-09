import streamlit as st
import google.generativeai as genai

genai.configure(api_key="Give your api key")

model = genai.GenerativeModel("gemini-2.5-flash")

code = st.text_area("Enter Code")

if st.button("Explain"):
    response = model.generate_content(
        f"Explain this code in simple terms:\n{code}"
    )
    st.write(response.text)