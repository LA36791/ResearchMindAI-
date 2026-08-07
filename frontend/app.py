import streamlit as st
import requests
import tempfile

from pdf_report import create_pdf_report

API_URL = "http://127.0.0.1:8000/research"

st.set_page_config(
    page_title="ResearchMindAI v5.0",
    page_icon="📚",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# Header
# -----------------------------

st.title("📚 ResearchMindAI v5.0")

st.caption(
    "Autonomous AI Research Agent | "
    "RAG + Evidence Verification + Citations + Confidence Scoring"
)

st.markdown("""
Ask a research question and the autonomous agent will:

🔍 Retrieve relevant research papers

🧠 Generate evidence-based reasoning

📑 Provide automatic citations

🔎 Verify factual support

📊 Calculate confidence score
""")

# -----------------------------
# User Input
# -----------------------------

question = st.text_area(
    "Enter your research question",
    height=120,
    placeholder="Example: Explain Transformer Architecture"
)

search = st.button(
    "🚀 Start Research",
    use_container_width=True
)

# -----------------------------
# Research
# -----------------------------

if search:

    if not question.strip():
        st.warning("Please enter a research question.")
        st.stop()

    with st.spinner("Autonomous research agent working..."):

        try:

            response = requests.post(
                API_URL,
                json={
                    "question": question
                },
                timeout=120
            )

            response.raise_for_status()

            data = response.json()

        except Exception as e:

            st.error("Backend connection failed")

            st.code(str(e))

            st.stop()

    st.session_state.history.append(question)

    st.success("Research completed successfully!")

    st.divider()

    # -----------------------------
    # Dashboard
    # -----------------------------

    st.subheader("📊 Research Intelligence")

    c1, c2, c3, c4, c5 = st.columns(5)

    confidence = data.get("confidence_score", 0)

    verification = data.get("verification_score", 0)

    evidence = data.get("evidence_strength", "Unknown")

    with c1:
        st.metric(
            "Confidence",
            f"{confidence}%"
        )

    with c2:
        st.metric(
            "Evidence",
            evidence
        )

    with c3:
        st.metric(
            "Verification",
            f"{verification}%"
        )

    with c4:
        st.metric(
            "Sources",
            data.get("supporting_sources", 0)
        )

    with c5:
        st.metric(
            "Time",
            f"{data.get('response_time_seconds',0)}s"
        )

    st.info(
        f"""
**Evidence Reason**

{data.get("evidence_reason","Not available")}
"""
    )

    # -----------------------------
    # Optimized Query
    # -----------------------------

    if data.get("optimized_query"):

        st.subheader("🔎 Optimized Research Query")

        st.code(data["optimized_query"])

    st.divider()

    # -----------------------------
    # AI Report
    # -----------------------------

    st.subheader("📖 AI Research Report")

    st.markdown(
        data.get(
            "answer",
            "No answer generated"
        )
    )

    st.divider()
        # -----------------------------
    # Evidence Verification
    # -----------------------------

    st.subheader("🔬 Evidence Verification")

    supported = data.get(
        "supported_claims",
        []
    )

    unsupported = data.get(
        "unsupported_claims",
        []
    )

    col1, col2 = st.columns(2)

    with col1:

        st.success("Supported Claims")

        if supported:

            for claim in supported:
                st.write("✅", claim)

        else:
            st.write("No supported claims reported.")

    with col2:

        st.warning("Unsupported Claims")

        if unsupported:

            for claim in unsupported:
                st.write("⚠️", claim)

        else:
            st.write("No unsupported claims.")

    st.divider()

    # -----------------------------
    # Agent Workflow
    # -----------------------------

    st.subheader("🤖 Autonomous Agent Workflow")

    workflow = data.get(
        "agent_status",
        []
    )

    if workflow:

        for step in workflow:
            st.success(step)

    else:

        st.info("Workflow information unavailable.")

    st.divider()

    # -----------------------------
    # Research Citations
    # -----------------------------

    st.subheader("📑 Research Citations")

    citations = data.get(
        "citations",
        []
    )

    if citations:

        for citation in citations:

            source = citation.get(
                "source",
                "Unknown Source"
            )

            page = citation.get(
                "page",
                "Unknown"
            )

            excerpt = citation.get(
                "excerpt",
                ""
            )

            with st.expander(
                f"📄 {source} | Page {page}"
            ):

                st.write(excerpt)

    else:

        st.info("No citations available.")

    st.divider()

    # -----------------------------
    # Export PDF
    # -----------------------------

    st.subheader("📥 Export Research Report")

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as tmp:

        create_pdf_report(
            tmp.name,
            question,
            data.get(
                "answer",
                ""
            ),
            confidence,
            evidence,
            verification,
            citations
        )

        with open(
            tmp.name,
            "rb"
        ) as pdf:

            st.download_button(
                label="📄 Download Research Report PDF",
                data=pdf,
                file_name="ResearchMindAI_Report.pdf",
                mime="application/pdf"
            )
            # -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("About")

st.sidebar.success("ResearchMindAI v5.0")

st.sidebar.markdown("""
### Features

✅ Retrieval-Augmented Generation (RAG)

✅ FastAPI Backend

✅ ChromaDB Vector Database

✅ Groq Llama 3.3 70B

✅ Query Optimization Agent

✅ Evidence Verification

✅ Automatic Citations

✅ Confidence Scoring

✅ Multi-Agent Workflow

---

Built for the **Rooman AI Challenge**
""")

st.sidebar.subheader("Recent Queries")

if st.session_state.history:

    for q in reversed(st.session_state.history[-5:]):

        st.sidebar.write("🔹", q)

else:

    st.sidebar.info("No research history yet.")