
import streamlit as st

from utils.pdf_processor import extract_text_from_pdf, create_chunks
from utils.embeddings import create_vector_database, search_documents
from utils.chatbot import generate_answer, generate_web_answer
from utils.web_search import search_web


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f7f8fa;
    color: #202938;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e5e7eb;
}

/* Header */

.brand-title {
    font-size: 28px;
    font-weight: 700;
    color: #172033;
    letter-spacing: -0.8px;
}

.brand-subtitle {
    color: #788397;
    font-size: 13px;
    margin-top: 5px;
}

/* Section labels */

.section-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    color: #8490a3;
    margin-bottom: 8px;
}

/* Upload area */

[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1px dashed #cbd2dc;
    border-radius: 12px;
    padding: 12px;
}

/* Buttons */

.stButton > button {
    border-radius: 8px;
    font-weight: 500;
    border: 1px solid #dce1e8;
}

/* Chat input */

[data-testid="stChatInput"] {
    border-radius: 12px;
}

/* Message labels */

.message-label {
    color: #64748b;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 8px;
}

/* Message cards */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
    border-color: #e2e6ed;
}

/* Footer */

.footer {
    text-align: center;
    font-size: 12px;
    color: #9aa3b2;
    padding: 25px 0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "file_name" not in st.session_state:
    st.session_state.file_name = None


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## DocuMind AI")

    st.caption("DOCUMENT INTELLIGENCE")

    st.divider()

    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.write("")

    st.markdown("### Workspace")

    st.caption(
        "Upload a document and ask questions "
        "to explore its contents."
    )

    st.divider()

    st.markdown("### How it works")

    st.caption(
        "01  Upload your PDF\n\n"
        "02  Ask a question\n\n"
        "03  Search document content\n\n"
        "04  Use web research if needed"
    )

    st.divider()

    st.caption("Powered by Streamlit · FAISS · Groq")


# ==========================================
# MAIN HEADER
# ==========================================

header_left, header_right = st.columns([4, 1])

with header_left:

    st.markdown(
        '<div class="brand-title">DocuMind AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">'
        'Your intelligent document research workspace'
        '</div>',
        unsafe_allow_html=True
    )

with header_right:

    st.markdown("**SYSTEM STATUS**")

    st.markdown(
        "<span style='color:#16845b;font-size:13px;'>"
        "● Ready"
        "</span>",
        unsafe_allow_html=True
    )

st.divider()


# ==========================================
# DOCUMENT UPLOAD
# ==========================================

st.markdown(
    '<div class="section-label">DOCUMENT</div>',
    unsafe_allow_html=True
)

st.markdown("### Upload your document")

st.caption(
    "Choose a PDF document to begin your research."
)

uploaded_file = st.file_uploader(
    "Choose PDF",
    type=["pdf"],
    label_visibility="collapsed",
    key="pdf_uploader"
)


# ==========================================
# PDF PROCESSING
# ==========================================

if uploaded_file:

    if st.session_state.file_name != uploaded_file.name:

        try:

            with st.spinner("Processing document..."):

                uploaded_file.seek(0)

                pages = extract_text_from_pdf(uploaded_file)

                chunks = create_chunks(pages)

                if not chunks:

                    st.error(
                        "No readable text found in this PDF."
                    )

                    st.stop()

                index, chunks = create_vector_database(chunks)

                st.session_state.index = index
                st.session_state.chunks = chunks
                st.session_state.file_name = uploaded_file.name
                st.session_state.messages = []

            st.success(
                f"Document processed successfully: {uploaded_file.name}"
            )

        except Exception as error:

            st.error(f"Document processing failed: {error}")

    else:

        st.success(
            f"Document ready: {uploaded_file.name}"
        )

else:

    if st.session_state.file_name is not None:

        st.session_state.file_name = None

        st.session_state.messages = []

        for key in ["index", "chunks"]:
            if key in st.session_state:
                del st.session_state[key]

    st.info("No document selected. Upload a PDF to get started.")


st.divider()


# ==========================================
# WELCOME SECTION
# ==========================================

if not st.session_state.messages:

    st.markdown("### Conversation")

    st.markdown("What would you like to know?")

    st.caption(
        "Ask questions about your document or explore "
        "additional information through web research."
    )

    card1, card2 = st.columns(2)

    with card1:

        with st.container(border=True):

            st.markdown("**Document Intelligence**")

            st.caption(
                "Find information, understand concepts "
                "and retrieve answers from your PDF."
            )

    with card2:

        with st.container(border=True):

            st.markdown("**Web Research**")

            st.caption(
                "Explore additional information when "
                "the answer is not in your document."
            )


# ==========================================
# CONVERSATION DISPLAY
# ==========================================

for message in st.session_state.messages:

    if message["role"] == "user":

        left, right = st.columns([1, 3])

        with right:

            st.markdown(
                '<div class="message-label">YOU</div>',
                unsafe_allow_html=True
            )

            with st.container(border=True):

                st.markdown(message["content"])

    else:

        left, right = st.columns([3, 1])

        with left:

            st.markdown(
                '<div class="message-label">DOCUMIND AI</div>',
                unsafe_allow_html=True
            )

            with st.container(border=True):

                st.markdown(message["content"])

                if message.get("sources"):

                    with st.expander("View sources"):

                        if message.get("source_type") == "PDF":

                            for page in message["sources"]:

                                st.write(f"PDF document — Page {page}")

                        elif message.get("source_type") == "Web":

                            for source in message["sources"]:

                                if source.get("url"):

                                    st.markdown(
                                        f"- [{source['title']}]"
                                        f"({source['url']})"
                                    )


# ==========================================
# CHAT INPUT
# ==========================================

question = st.chat_input(
    "Ask a question about your document..."
)


# ==========================================
# QUESTION PROCESSING
# ==========================================

if question:

    if not uploaded_file or not st.session_state.get("index"):

        st.warning(
            "Please upload a PDF before asking a question."
        )

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        try:

            with st.spinner("DocuMind AI is researching..."):

                # SEARCH PDF

                results = search_documents(
                    question,
                    st.session_state.index,
                    st.session_state.chunks
                )

                threshold = 0.35

                relevant_results = [
                    item for item in results
                    if item["score"] >= threshold
                ]

                # ANSWER FROM PDF

                if relevant_results:

                    context = "\n\n".join([
                        f"Page {item['page']}:\n{item['text']}"
                        for item in relevant_results
                    ])

                    answer = generate_answer(
                        question,
                        context
                    )

                    source_pages = sorted(set(
                        item["page"]
                        for item in relevant_results
                    ))

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": source_pages,
                        "source_type": "PDF"
                    })

                # WEB SEARCH FALLBACK

                else:

                    web_results = search_web(
                        question,
                        max_results=5
                    )

                    if web_results:

                        answer = generate_web_answer(
                            question,
                            web_results
                        )

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer,
                            "sources": web_results,
                            "source_type": "Web"
                        })

                    else:

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": (
                                "I couldn't find a reliable answer "
                                "in your PDF or through web search."
                            )
                        })

        except Exception as error:

            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Something went wrong: {error}"
            })

        st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div class="footer">
        DocuMind AI · Document Intelligence Workspace
        <br><br>
        AI-generated responses may contain errors.
        Verify important information with the original sources.
    </div>
    """,
    unsafe_allow_html=True
)
