
import os
import streamlit as st

from ingest import ingest_documents
from rag_pipeline import ask_basic, ask_university


st.set_page_config(
    page_title="University AI Assistant",
    page_icon="🎓"
)

st.title("🎓 University AI Assistant")

st.write(
    "Upload university PDF documents and ask questions."
)


# ----------------------------------
# PDF UPLOAD
# ----------------------------------

st.header("Upload University Documents")

uploaded_files = st.file_uploader(
    "Choose PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("Upload and Process Documents"):

    if not uploaded_files:

        st.warning("Please select PDF files.")

    else:

        os.makedirs("documents", exist_ok=True)

        for uploaded_file in uploaded_files:

            file_path = os.path.join(
                "documents",
                os.path.basename(uploaded_file.name)
            )

            with open(file_path, "wb") as file:

                file.write(uploaded_file.getbuffer())

        with st.spinner("Processing PDF documents..."):

            ingest_documents()

        st.success("Documents processed successfully!")


# ----------------------------------
# SELECT RAG METHOD
# ----------------------------------

st.header("Ask a Question")

method = st.selectbox(
    "Select RAG method",
    [
        "Enhanced RAG",
        "Basic RAG"
    ]
)


question = st.text_input(
    "Enter your university-related question:"
)


if st.button("Get Answer"):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Generating answer..."):

            if method == "Basic RAG":

                result = ask_basic(question)

            else:

                result = ask_university(question)

        st.subheader("Answer")

        st.write(result["answer"])

        st.subheader("Sources")

        if result["sources"]:

            for source in result["sources"]:

                st.write(
                    f"📄 {source['document']} "
                    f"- Page {source['page']}"
                )

        else:

            st.write("No sources found.")

        st.caption(
            f"Response time: {result['latency']:.2f} seconds"
        )
