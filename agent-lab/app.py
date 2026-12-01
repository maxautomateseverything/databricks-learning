import streamlit as st
from orchestrator import orchestrator

st.set_page_config(
    page_title="Multi-Agent Support",
    page_icon="🤖"
)

st.caption(
    "An orchestrator with technical and policy specialist agents."
)

question = st.text_area(
    "How can we help you?"
)

if st.button("Submit") and question.strip():

    with st.spinner("Consulting specialist agents..."):

        try:
            response = orchestrator(question)
            st.write(response)

        except Exception as exc:
            st.error(f"Invocation failed: {exc}")