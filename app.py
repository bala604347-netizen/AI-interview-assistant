import streamlit as st
from groq import Groq
st.set_page_config(page_title = "ai_interview_assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("creat by:sahana")
role = st.selectbox("job role",["python developer","java developer","data analyst","full stack developer"])
