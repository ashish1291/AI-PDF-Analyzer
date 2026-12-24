# 📄 DocuMind AI – AI PDF Analyzer

An AI-powered PDF analyzer that allows users to upload PDF documents, extract their text, and ask questions to get instant AI-generated answers.

## 🚀 Features

- **PDF Upload:** Upload PDF documents directly.
- **Text Extraction:** Extract text from PDF files using PyMuPDF.
- **AI-Powered Q&A:** Ask questions about your uploaded documents.
- **Interactive Chat:** Chat with your PDF using a conversational interface.
- **Chat History:** View previous questions and AI responses.
- **Clear Chat:** Reset the conversation whenever needed.
- **Modern UI:** Clean and responsive interface built with Streamlit.

## 🛠️ Technologies Used

- Python
- Streamlit
- PyMuPDF
- Requests
- Ollama
- Llama 3.2

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/ashish1291/AI-PDF-Analyzer.git
cd AI-PDF-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and start Ollama

Download Ollama from https://ollama.com/

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running locally.

### 6. Run the application

```bash
streamlit run interface.py
```

Open the local URL displayed in your terminal to use the application.

## 📂 Project Structure

```text
AI-PDF-Analyzer/
│
├── interface.py
├── main.py
├── requirements.txt
├── .gitignore
├── goku.jpg
└── README.md
```

## 🔮 Future Improvements

- Support for multiple PDF documents.
- Improved document understanding.
- Better handling of scanned PDFs.
- Chat history persistence.

## 👨‍💻 Author

**Ashish**

GitHub: https://github.com/ashish1291

---

*Built with Python, Streamlit and Ollama.*