
import streamlit as st
import pymupdf
import requests
import base64
from pathlib import Path

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide"
)


if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_version" not in st.session_state:
    st.session_state.chat_version = 0


image_path = Path(__file__).parent / "goku.jpg"

goku_background = ""

if image_path.exists():
    with open(image_path, "rb") as image_file:
        image_data = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    goku_background = f"""
        background-image:
            linear-gradient(
                rgba(247, 249, 255, 0.84),
                rgba(247, 249, 255, 0.84)
            ),
            url("data:image/jpeg;base64,{image_data}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    """
else:
    st.warning("goku.jpg not found in the project folder.")


st.markdown(f"""
<style>
.stApp {{
    {goku_background}
    background-color: #f7f9ff;
}}

header[data-testid="stHeader"] {{
    background: transparent;
}}

.block-container {{
    max-width: 1050px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}}

.hero {{
    background: linear-gradient(120deg, #182c55, #4859a9);
    padding: 30px;
    border-radius: 22px;
    color: white;
    margin-bottom: 24px;
    box-shadow: 0 12px 35px rgba(45, 65, 125, 0.18);
}}

.hero h1 {{
    color: white;
    font-size: 34px;
    margin-bottom: 8px;
}}

.hero p {{
    color: #e0e8ff;
    font-size: 16px;
    margin-bottom: 0;
}}

div[data-testid="stFileUploader"] {{
    background: rgba(255,255,255,0.88);
    padding: 18px;
    border: 1px solid #dce4fa;
    border-radius: 16px;
}}

div[data-testid="stTextInput"] input {{
    border-radius: 12px;
    border: 1px solid #cbd5ed;
    background: rgba(255,255,255,0.96);
}}

.stButton > button {{
    border-radius: 12px;
    border: none;
    background: #4056a1;
    color: white;
    font-weight: 600;
    min-height: 43px;
    transition: 0.2s;
}}

.stButton > button:hover {{
    background: #293e83;
    color: white;
}}

div[data-testid="stChatMessage"] {{
    background: rgba(255,255,255,0.90);
    border: 1px solid #e0e6f4;
    border-radius: 16px;
    padding: 14px;
    margin-bottom: 12px;
}}

.section-title {{
    color: #26365d;
    font-size: 21px;
    font-weight: 700;
    margin: 18px 0 12px 0;
}}

div[data-testid="stExpander"] {{
    background: rgba(255,255,255,0.82);
    border-radius: 14px;
    border: 1px solid #e0e6f4;
}}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <h1>📄 DocuMind AI</h1>
    <p>Your documents. Your questions. Instant AI-powered answers.</p>
</div>
""", unsafe_allow_html=True)

# ---------- PDF UPLOAD ----------
st.markdown(
    '<div class="section-title">01 · Upload your document</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file:
    try:
        pdf = pymupdf.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        text = ""
        for page in pdf:
            text += page.get_text()

        pdf.close()

        if not text.strip():
            st.warning(
                "No selectable text found. This may be a scanned PDF."
            )
        else:
            st.success(f"📎 {uploaded_file.name} · PDF ready")

            with st.expander("Preview extracted text"):
                st.write(f"Total characters: {len(text)}")
                st.text_area(
                    "PDF content",
                    text,
                    height=180,
                    disabled=True
                )

            st.markdown(
                '<div class="section-title">'
                '02 · Chat with your PDF</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns([5, 1])

            with col1:
                st.caption(
                    "Ask questions about your document."
                )

            with col2:
                if st.button(
                    "Clear chat",
                    use_container_width=True
                ):
                    st.session_state.messages = []
                    st.session_state.chat_version += 1
                    st.rerun()

            # Display chat history
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.write(message["content"])

            question = st.text_input(
                "Your question",
                placeholder="e.g. Summarize this PDF...",
                key=(
                    f"question_{st.session_state.chat_version}_"
                    f"{len(st.session_state.messages)}"
                )
            )

            if st.button("✨ Ask AI", use_container_width=True):
                if question.strip():
                    with st.spinner(
                        "Reading your document and thinking..."
                    ):
                        try:
                            response = requests.post(
                                "http://localhost:11434/api/chat",
                                json={
                                    "model": "llama3.2",
                                    "messages": [
                                        {
                                            "role": "system",
                                            "content": (
                                                "Answer using only the "
                                                "provided PDF text. "
                                                "If the answer is missing, "
                                                "say so clearly. "
                                                "Do not invent facts."
                                            )
                                        },
                                        {
                                            "role": "user",
                                            "content": (
                                                f"PDF text:\n{text}\n\n"
                                                f"Question: {question}"
                                            )
                                        }
                                    ],
                                    "stream": False
                                },
                                timeout=180
                            )

                            response.raise_for_status()
                            answer = response.json()[
                                "message"
                            ]["content"]

                            st.session_state.messages.append({
                                "role": "user",
                                "content": question
                            })

                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": answer
                            })

                            st.session_state.chat_version += 1
                            st.rerun()

                        except requests.RequestException as error:
                            st.error(
                                f"Could not connect to Ollama: {error}"
                            )

    except Exception as error:
        st.error(f"Could not read this PDF: {error}")

else:
    st.info(
        "👆 Upload a PDF above to start chatting with your document."
    )
