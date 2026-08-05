import streamlit as st
import requests

st.set_page_config(
    page_title="ResearchMindAI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 ResearchMindAI")
st.write("Ask any research question and receive an AI-generated answer with citations.")

question = st.text_area(
    "Enter your research question",
    height=150
)

if st.button("Ask AI"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/research",
                    json={
                        "question": question
                    }
                )

                if response.status_code == 200:

                    data = response.json()

                    st.subheader("Answer")
                    st.write(data["answer"])

                    st.subheader("Citations")

                    for cite in data["citations"]:
                        st.markdown(
                            f"""
**Source:** {cite['source']}

**Page:** {cite['page']}

> {cite['content']}
"""
                        )

                else:
                    st.error("Backend returned an error.")

            except Exception as e:
                st.error(str(e))