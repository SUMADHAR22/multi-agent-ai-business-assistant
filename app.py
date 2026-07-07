import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

st.title("🤖 Multi-Agent AI Business Automation Assistant")

agent = st.selectbox(
    "Choose an Agent",
    [
        "Research Agent",
        "Email Agent",
        "Meeting Assistant",
        "Report Generation Agent"
    ]
)

user_input = st.text_area("Enter your task")

if st.button("Run Agent"):

    if agent == "Research Agent":
        prompt = f"Research and summarize this topic: {user_input}"

    elif agent == "Email Agent":
        prompt = f"Draft or rewrite this professional email: {user_input}"

    elif agent == "Meeting Assistant":
        prompt = f"Summarize this meeting transcript and extract action items: {user_input}"

    elif agent == "Report Generation Agent":
        prompt = f"Generate a professional business report for: {user_input}"

    response = model.generate_content(prompt)

    st.subheader("Agent Response")
    st.write(response.text)