import streamlit as st
from groq import Groq
st.set_page_config(page_title = "ai_interview_assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("creat by:sahana")
role = st.selectbox("job role",["python developer","java developer","data analyst","full stack developer"])
key = st.secrets["groq_api_key"]
client = Groq(api_key = key)

prompt = "Generate 5 interview questions for the role of" + role
if st.button("generate response"):
 response = client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[
        {
           "role": "system",
           "content": "you are a 10 years experienced technical interviewer." 
        },
        {
            "role": "user",
            "content":prompt
        }],
    temperature=0.7,
    max_tokens=1000
)
  output = response.choices[0].message.content
 st.write(output)
