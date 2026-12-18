
import os
import tempfile
import hashlib
import streamlit as st

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate


# -----------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Multi PDF RAG Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Multi-PDF RAG Assistant")
st.write(
    "Upload multiple PDF documents and ask questions "
    "across all your documents using AI."
)

st.divider()


# -----------------------------------
# 2. API KEY CONFIGURATION
# -----------------------------------

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error(
        "OPENAI_API_KEY not found. "
        "Please configure your API key in the terminal."
    )
    st.stop()


# -----------------------------------
# 3. SESSION STATE
# -----------------------------------

if "store" not in st.session_state:
    st.session_state.store = None

if "indexed_files" not in st.session_state:
    st.session_state.indexed_files = []

if "file_hash" not in st.session_state:
    st.session_state.file_hash = None


# -----------------------------------
# 4. PDF UPLOAD
# -----------------------------------

st.subheader("📂 Upload Your PDF Documents")

uploaded_files = st.file_uploader(
    "Select multiple PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


# -----------------------------------
# 5. BUILD KNOWLEDGE BASE
# -----------------------------------

if uploaded_files:

    current_hash = hashlib.sha256(
        b"".join(
            f.name.encode() + f.getvalue()
            for f in uploaded_files
        )
    ).hexdigest()

    st.write("### Uploaded Documents")

    for file in uploaded_files:
        st.write(f"📄 {file.name}")

    if st.button("🚀 Build Knowledge Base", type="primary"):

        if current_hash != st.session_state.file_hash:

            all_chunks = []

            splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=150
            )

            progress = st.progress(0)
            status = st.empty()

            try:
                for index, file in enumerate(uploaded_files):

                    status.write(
                        f"Processing: {file.name}"
                    )

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temp_file:

                        temp_file.write(file.getvalue())
                        temp_path = temp_file.name

                    try:
                        loader = PyPDFLoader(temp_path)
                        documents = loader.load()

                        for doc in documents:
                            doc.metadata["source"] = file.name

                        chunks = splitter.split_documents(
                            documents
                        )

                        all_chunks.extend(chunks)

                    finally:
                        os.remove(temp_path)

                    progress.progress(
                        (index + 1) / len(uploaded_files)
                    )

                if not all_chunks:
                    st.error(
                        "No readable text found in the uploaded PDFs."
                    )
                    st.stop()

                status.write("Creating embeddings and FAISS database...")

                embeddings = OpenAIEmbeddings(
                    model="text-embedding-3-small",
                    api_key=api_key
                )

                vector_store = FAISS.from_documents(
                    all_chunks,
                    embeddings
                )

                st.session_state.store = vector_store
                st.session_state.file_hash = current_hash
                st.session_state.indexed_files = [
                    f.name for f in uploaded_files
                ]

                st.success(
                    f"Successfully indexed {len(all_chunks)} chunks!"
                )

                st.success(
                    f"Processed {len(uploaded_files)} PDF documents."
                )

            except Exception as e:
                st.error(f"Indexing error: {e}")

        else:
            st.info("These PDFs are already indexed.")


# -----------------------------------
# 6. DISPLAY INDEX INFORMATION
# -----------------------------------

if st.session_state.store is not None:

    st.divider()

    st.subheader("✅ Knowledge Base Ready")

    st.write(
        "Indexed files:",
        ", ".join(st.session_state.indexed_files)
    )

    st.success("Your PDFs are ready for questions!")


# -----------------------------------
# 7. QUESTION AND ANSWER SECTION
# -----------------------------------

if st.session_state.store is not None:

    st.divider()

    st.subheader("💬 Ask Questions About Your PDFs")

    question = st.text_input(
        "Enter your question:",
        placeholder="Example: What is the company leave policy?"
    )

    if st.button("🔍 Get Answer", type="primary"):

        if question.strip():

            with st.spinner("Searching documents and generating answer..."):

                try:
                    # Retrieve relevant document chunks
                    retriever = st.session_state.store.as_retriever(
                        search_kwargs={"k": 8}
                    )

                    docs = retriever.invoke(question)

                    if not docs:
                        st.warning("No relevant information found.")
                        st.stop()

                    # Prepare context with source details
                    context = ""

                    for doc in docs:
                        page = doc.metadata.get("page", "Unknown")

                        if isinstance(page, int):
                            page = page + 1

                        source = doc.metadata.get(
                            "source", "Unknown file"
                        )

                        context += (
                            f"\n\nSOURCE: {source}, PAGE: {page}\n"
                            f"CONTENT: {doc.page_content}\n"
                        )

                    # LLM
                    llm = ChatOpenAI(
                        model="gpt-4o-mini",
                        temperature=0,
                        api_key=api_key
                    )

                    prompt = ChatPromptTemplate.from_messages([
                        (
                            "system",
                            """
                            You are a helpful Multi-PDF RAG assistant.

                            Answer the question using ONLY the
                            provided document context.

                            Rules:
                            1. Do not invent information.
                            2. If the answer is not available,
                               clearly say so.
                            3. If two or more documents provide
                               conflicting information, explain
                               the disagreement clearly.
                            4. Do not silently choose one
                               conflicting answer.
                            5. Mention which document provides
                               each conflicting statement.
                            6. Keep the answer clear and simple.
                            """
                        ),
                        (
                            "human",
                            """
                            QUESTION:
                            {question}

                            DOCUMENT CONTEXT:
                            {context}

                            Give a factual answer based only
                            on the supplied context.
                            """
                        )
                    ])

                    chain = prompt | llm

                    response = chain.invoke({
                        "question": question,
                        "context": context
                    })

                    # Display answer
                    st.subheader("🤖 AI Answer")

                    st.write(response.content)

                    # Display sources
                    st.divider()

                    st.subheader("📑 Answer Sources")

                    seen_sources = set()

                    for doc in docs:

                        source = doc.metadata.get(
                            "source", "Unknown file"
                        )

                        page = doc.metadata.get(
                            "page", "Unknown"
                        )

                        if isinstance(page, int):
                            page = page + 1

                        source_key = (source, page)

                        if source_key not in seen_sources:

                            seen_sources.add(source_key)

                            st.info(
                                f"📄 File: {source} | "
                                f"📖 Page: {page}"
                            )

                    st.caption(
                        f"Retrieved {len(docs)} relevant chunks "
                        f"from your PDF knowledge base."
                    )

                except Exception as e:
                    st.error(f"Answer generation error: {e}")

        else:
            st.warning("Please enter a question.")


# -----------------------------------
# 8. FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Multi-PDF RAG Assistant | "
    "Built with Python, LangChain, OpenAI, FAISS and Streamlit"
)
