import requests
import streamlit as st

API_BASE_URL = "http://127.0.0.1:8003"

st.set_page_config(
    page_title="AI Document Intelligence",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Document Intelligence")
st.caption("Upload documents and ask questions using AI-powered RAG.")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_documents" not in st.session_state:
    st.session_state.uploaded_documents = []

# Sidebar
with st.sidebar:
    st.header("System Status")

    try:
        health_response = requests.get(
            f"{API_BASE_URL}/health",
            timeout=5
        )

        if health_response.status_code == 200:
            st.success("API Connected")
        else:
            st.error("API Unavailable")

    except requests.RequestException:
        st.error("API Offline")

    st.divider()

    st.header("Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"]
    )

    if uploaded_file is not None:
        if st.button("Upload and Index", use_container_width=True):
            with st.spinner("Uploading and indexing document..."):
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/upload",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                "application/pdf"
                            )
                        },
                        timeout=300
                    )

                    if response.status_code == 200:
                        result = response.json()

                        st.success("Document indexed successfully!")

                        st.json(result["result"])

                        if uploaded_file.name not in st.session_state.uploaded_documents:
                            st.session_state.uploaded_documents.append(
                                uploaded_file.name
                            )
                    else:
                        st.error(f"Upload failed: {response.text}")

                except requests.RequestException as exc:
                    st.error(f"API request failed: {exc}")

    st.divider()

    st.header("Indexed Documents")

    if st.session_state.uploaded_documents:
        for document in st.session_state.uploaded_documents:
            st.write(f"📄 {document}")
    else:
        st.caption("Upload a PDF to get started.")

    st.divider()

    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Main chat section
st.subheader("Ask your documents")

st.info(
    "Upload and index a PDF using the sidebar, "
    "then ask a question about its contents."
)

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View sources"):
                for source in message["sources"]:
                    st.write(
                        f"📄 {source['file_name']} | "
                        f"Page {source['page']} | "
                        f"Chunk {source['chunk']}"
                    )


# Chat input
question = st.chat_input("Ask a question about your documents...")

if question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating answer..."):
            try:
                response = requests.post(
                    f"{API_BASE_URL}/ask",
                    json={
                        "question": question,
                        "top_k": 3
                    },
                    timeout=180
                )

                if response.status_code == 200:
                    result = response.json()

                    answer = result.get(
                        "answer",
                        "No answer was returned."
                    )

                    sources = result.get("sources", [])

                    st.markdown(answer)

                    if sources:
                        with st.expander("View sources"):
                            for source in sources:
                                st.write(
                                    f"📄 {source['file_name']} | "
                                    f"Page {source['page']} | "
                                    f"Chunk {source['chunk']}"
                                )

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "sources": sources
                        }
                    )

                else:
                    error_message = f"API Error: {response.text}"
                    st.error(error_message)

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": error_message
                        }
                    )

            except requests.RequestException as exc:
                error_message = f"Request failed: {exc}"
                st.error(error_message)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message
                    }
                )