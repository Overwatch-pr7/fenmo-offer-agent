# Offer Letter Generator – Fenmo AI Internship Assignment

This is a full-stack agentic system that generates HR-compliant offer letters based on company policies and employee metadata.

---

## Features

- Parses HR policy PDFs (leave, WFH, travel)
- Uses OpenAI + FAISS to answer HR-specific questions per employee
- Formats a realistic offer letter using metadata
- Streamlit frontend for simple UI
- Download offer letter as PDF

---

## How to Run Locally

git clone <your-repo-link>
cd fenmo-offer-agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
OPENAI_API_KEY
python build_chunks.py
streamlit run app.py

---

## Notes
1) You can safely enable allow_dangerous_deserialization=True in FAISS.load_local() since this index is locally generated.

2) FAISS is used instead of Chroma to avoid SQLite compatibility issues.

3) Due to lack of a functional API key I was unable to test the agentic system completely but would love to work on fixing any errors if they arise in the future with appropriate resources.

---

## Author
Soham Roy – SWE Backend + AI Internship @ Fenmo AI
BITS Pilani | 2023A7PS0564P
