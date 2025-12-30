import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_URL = f"http://{os.getenv('FASTAPI_HOST','127.0.0.1')}:{os.getenv('FASTAPI_PORT','8000')}/query/"

st.title("Explainable Text-to-SQL Demo")

question = st.text_input("Enter your question:")

if st.button("Generate SQL"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating SQL..."):
            response = requests.post(API_URL, json={"question": question})
            if response.status_code == 200:
                data = response.json()
                st.subheader("Generated SQL")
                st.code(data["sql"])
                st.subheader("Explanation")
                st.write(data["explanation"])
                st.subheader("Query Results")
                if data["results"]:
                    st.table(data["results"])
                else:
                    st.info("No results returned.")
            else:
                st.error("Error generating SQL. Check API.")
