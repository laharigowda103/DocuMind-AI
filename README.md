# DocuMind AI 📄

An AI-powered document intelligence assistant that extracts information from PDFs, answers questions using semantic search and Groq LLMs, and retrieves additional information through web research.

## 🚀 Features

- **PDF Upload:** Upload and process PDF documents.
- **Text Extraction:** Extract text from uploaded PDFs.
- **Semantic Search:** Find relevant information using Sentence Transformers and FAISS.
- **AI-Powered Q&A:** Get answers using Groq LLMs.
- **Web Research:** Retrieve additional information when answers are not available in the uploaded PDF.
- **Source References:** View relevant PDF page references and web sources.

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq LLM API
- Sentence Transformers
- FAISS
- PyMuPDF
- Wikipedia API

## 📁 Project Structure

```text
DocuMind-AI/
│
├── utils/
│   ├── chatbot.py
│   ├── embeddings.py
│   ├── pdf_processor.py
│   └── web_search.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/laharigowda103/DocuMind-AI.git
```

2. Navigate to the project folder:

```bash
cd DocuMind-AI
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment (Windows):

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file in the project folder and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

7. Run the application:

```bash
streamlit run app.py
```

## 💡 How It Works

1. Upload a PDF document.
2. The application extracts and processes the document text.
3. Text is converted into embeddings and stored for semantic retrieval.
4. Ask questions about the uploaded document.
5. The system retrieves relevant content and generates answers using a Groq LLM.
6. If the answer is not available in the PDF, web research provides additional information.

## 👩‍💻 Author

**Lahari Gowda**

GitHub: https://github.com/laharigowda103

---

⭐ If you find this project interesting, consider giving it a star!
