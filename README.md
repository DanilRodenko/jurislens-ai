# ⚖️ JurisLens AI — Contract Analysis Tool

> AI-powered legal document auditor built with Streamlit and Groq API. Upload a contract and get instant risk analysis, key data extraction, and an interactive Q&A — no lawyer required.

🔗 **Live Demo:** [jurislens on Streamlit Cloud](https://jurislens-ai.streamlit.app) ← *замени на свою реальную ссылку*

---

## 🚀 What It Does

Upload a contract in PDF, DOCX, or image format (JPG/PNG) and get:

- **📊 Summary Table** — extracts key parameters: parties, payment terms, contract value, governing law, termination notice, and more
- **🚩 Risk Audit** — acts as a Senior Legal Counsel, identifies red flags (penalties, IP clauses, liability, termination risks) with clause references and mitigation advice
- **💬 Chat with Doc** — ask any question about the contract in plain English
- **📝 Raw Text View** — see the full extracted text
- **📥 Download Report** — export the risk audit as a TXT file

---

## 🧠 Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| AI / LLM | Groq API — `llama-3.3-70b-versatile` (text), `llama-4-scout-17b` (vision/OCR) |
| Document parsing | pdfplumber (PDF), python-docx (DOCX) |
| Image OCR | Llama 4 Scout via vision API |
| PDF export | fpdf |
| Deployment | Streamlit Cloud |

---

## 🏗️ Project Structure

```
jurislens-ai/
├── app.py                  # Main Streamlit app
├── models/
│   └── provider.py         # Groq API client (text + vision)
├── processors/
│   └── extractor.py        # PDF, DOCX, image text extraction
├── prompts/
│   ├── audit.txt           # Risk audit prompt (Senior Legal Counsel persona)
│   ├── extract.txt         # Key data extraction prompt
│   └── vision_ocr.txt      # OCR prompt for scanned documents
├── requirements.txt
└── README.md
```

---

## ⚙️ How to Run Locally

```bash
git clone https://github.com/DanilRodenko/jurislens-ai
cd jurislens-ai
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
APP_PASSWORD = "your_access_password"
```

```bash
streamlit run app.py
```

---

## 💡 Key Features

**Multi-format support** — handles text PDFs, Word documents, and scanned image contracts via vision LLM

**Structured risk output** — each risk includes: name, clause reference with direct quote, explanation of danger, and actionable mitigation advice

**Low temperature inference** — `temperature=0.1` ensures consistent, legally accurate responses

**Session state management** — documents and results cached in session to avoid redundant API calls

**Password-protected access** — built for private client deployment

---

## 📌 Background

Built as a freelance project on Upwork for a legal professional who needed a fast way to review contractor agreements. The tool reduces contract review time from hours to minutes by surfacing the most critical risk clauses automatically.

---

## 👤 Author

**Danil Rodenko** — Data Scientist & AI Developer  
📍 Limerick, Ireland  
🔗 [github.com/DanilRodenko](https://github.com/DanilRodenko) | [danil.rodenko@gmail.com](mailto:danil.rodenko@gmail.com)
