
import streamlit as st

from src.pdf_reader import extract_text
from src.text_processor import split_text
from src.embeddings import create_embeddings, search_context
from src.qa_system import generate_answer

st.set_page_config(
    page_title="Document QA System",
    page_icon="📄",
    layout="wide"
)

st.title("AI-Powered Document Question Answering System")

st.write(
    "Upload a PDF document and ask questions about its content."
)

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    with st.spinner("Extracting document text..."):
        text = extract_text(uploaded_file)

    if not text.strip():
        st.error("No readable text found in the PDF.")

    else:
        with st.spinner("Processing document..."):
            chunks = split_text(text)
            embeddings = create_embeddings(chunks)

        st.success("Document processed successfully!")

        question = st.text_input(
            "Enter your question:"
        )

        if st.button("Get Answer"):

            if question.strip():

                with st.spinner("Generating answer..."):

                    context = search_context(
                        question,
                        chunks,
                        embeddings
                    )

                    answer = generate_answer(
                        question,
                        context
                    )

                st.subheader("Answer")
                st.write(answer)

            else:
                st.warning("Please enter a question.")
