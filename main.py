import pymupdf
pdf = pymupdf.open("sample/res.pdf")

print("Total pages:", len(pdf))

text = ""

for page in pdf:
    text += page.get_text()

print(text)
print("Total characters:", len(text))


print("Resume Summary:")

start = text.find("Summary")
end = text.find("Education")

print(text[start:end])
pdf.close()



# this is the original code for the ai pdf analyzer

import streamlit as st
import pymupdf
import requests

st.title("AI PDF Analyzer")

if "messages" not in st.session_state:
    st.session_state.messages = []

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    pdf = pymupdf.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    )

    text = ""
    for page in pdf:
        text += page.get_text()

    pdf.close()

    st.success("PDF read successfully!")
    st.write("Total characters:", len(text))
    st.text_area("Extracted Text", text, height=200)

    # Display previous questions and answers
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.text_input(
        "Ask something about your PDF",
        key=f"question_{len(st.session_state.messages)}"
    )

    if st.button("Ask AI"):
        if question.strip():
            with st.spinner("AI is thinking..."):
                try:
                    response = requests.post(
                        "http://localhost:11434/api/chat",
                        json={
                            "model": "llama3.2",
                            "messages": [
                                {
                                    "role": "system",
                                    "content": (
                                        "Answer using the provided PDF text. "
                                        "If the answer is missing, say so clearly."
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
                    answer = response.json()["message"]["content"]

                    st.session_state.messages.append(
                        {"role": "user", "content": question}
                    )
                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer}
                    )

                    st.rerun()

                except requests.RequestException as error:
                    st.error(f"AI connection error: {error}")

