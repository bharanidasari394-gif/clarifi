
import streamlit as st

st.set_page_config(
    page_title="Clarifi-Smart",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Clarifi-Smart")
st.subheader("Documents, Smarter Actions")

st.write(
    "Your AI-powered document assistant. "
    "Upload documents, generate summaries, "
    "ask questions and identify important actions."
)

st.info("Welcome to Clarifi-Smart!")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a feature",
    [
        "Dashboard",
        "Upload Document",
        "Document Summary",
        "Ask AI",
        "Smart Actions"
    ]
)

if page == "Dashboard":
    st.header("Dashboard")
    st.write("Welcome to your document assistant.")

elif page == "Upload Document":
    st.header("Upload Document")
    uploaded_file = st.file_uploader(
        "Choose a document",
        type=["pdf", "docx", "xlsx", "txt", "png", "jpg", "jpeg"]
    )

    if uploaded_file:
        st.success(f"Selected: {uploaded_file.name}")

elif page == "Document Summary":
    st.header("Document Summary")
    st.write("Your document summary will appear here.")

elif page == "Ask AI":
    st.header("Ask AI")
    question = st.text_input("Ask a question about your document")

    if st.button("Submit Question"):
        if question.strip():
            st.write("Question received:", question)
        else:
            st.warning("Please enter a question.")

elif page == "Smart Actions":
    st.header("Smart Actions")
    st.write("Tasks and deadlines will appear here.")
