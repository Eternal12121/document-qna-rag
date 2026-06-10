import streamlit as st
from rag import ask_question

st.set_page_config(page_title="Document QnA")

st.title("📄 Document QnA using RAG")

question = st.text_input("Ask a question")

if st.button("Submit"):

    if question:

        answer, chunks = ask_question(question)

        st.subheader("Retrieved Chunks")

        for i, chunk in enumerate(chunks, start=1):
            st.write(f"### Chunk {i}")
            st.write(chunk["chunk"])

        st.subheader("Answer")
        st.success(answer)