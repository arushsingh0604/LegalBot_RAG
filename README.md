# LegalBot — AI-Powered Legal Assistant (RAG)

![LegalBot Banner](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/Docs/Architechture_LegalBot.png)

Educational project: Legal awareness assistant for Indian citizens using Retrieval-Augmented Generation (RAG) with Google Gemini and FAISS. LegalBot helps generate legal guidance and structured documents (consumer complaints, FIR drafts, RTI applications) by retrieving relevant passages from a curated knowledge base and composing user-facing answers.

> Not legal advice. This project is intended for educational/demonstration purposes only.

## Quick summary
- One-line purpose: Provide concise, retrieval-backed legal guidance and document drafts for common Indian legal domains.
- Primary user: Students, demonstrators, and developers exploring RAG systems and legal information tools.
- Highlights: Streamlit UI, FAISS vectorstore built from plain-text legal documents, Google Gemini for embeddings + generative responses, safety/emergency detection for crisis queries.

### Stack
- Language(s): Python 3.11
- Framework / runtime: Streamlit (web UI)
- Notable libraries:
  - langchain + langchain-community (pipeline + loaders + text splitters)
  - langchain-google-genai / google-generativeai (embeddings & LLM)
  - faiss-cpu (vector database)
  - python-dotenv (env management)

---

## Project structure (top-level)
```
README.md                    <- (this file)
app.py                       <- Streamlit app (UI + tool choices)
rag.py                       <- RAG pipeline: embeddings, retriever, LLM prompt + emergency detection
build_index.py               <- Load data/ text files, split, embed, create FAISS store
requirements.txt             <- Python dependencies
domain_tone.txt              <- Tone / instruction guide for LLM responses
data/                        <- Knowledge base: legal domain .txt files (consumer, cybercrime, family, ...)
vectorstore/                 <- Saved FAISS index (created by build_index.py)
ScreenShots/                 <- UI screenshots used below
Docs/                        <- Architecture image, report and presentation
evaluation/                  <- (evaluation assets)
.env                         <- local env variables (GOOGLE_API_KEY)
__pycache__/                 <- compiled python files (ignored in production)
```

How it fits together
- build_index.py loads plain-text legal documents from `data/`, splits them into chunks, creates embeddings via Google Gemini embeddings, and saves a FAISS vectorstore to `vectorstore/`.
- rag.py loads the FAISS vectorstore + embeddings, creates a retriever, and calls the Google generative model with a context-based prompt. It also contains emergency detection and a tone guide read from `domain_tone.txt`.
- app.py is the Streamlit front-end: it presents a chat interface and specialized tools (Consumer Complaint Generator, FIR Draft Generator, RTI Application Generator). All user queries are routed to `ask_legalbot()` in `rag.py`.

---

## How to run (shortest path)
1. Clone
```bash
git clone https://github.com/arushsingh0604/LegalBot_RAG.git
cd LegalBot_RAG
```

2. Create a virtual environment and install
```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
# .venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

3. Create a `.env` file at repo root containing:
```
GOOGLE_API_KEY=your_google_api_key_here
```
(You must have access to the Google Generative AI APIs and an API key.)

4. Build the vector index (one-time; run whenever `data/` changes)
```bash
python build_index.py
```
This reads `data/*.txt`, splits into chunks, computes embeddings, and saves the FAISS index into `vectorstore/`.

5. Run the Streamlit app
```bash
streamlit run app.py
```
Open the URL printed by Streamlit (typically http://localhost:8501).

Notes:
- If you already have a pre-built `vectorstore/` in the repo, step (4) can be skipped.
- The environment variable `GOOGLE_API_KEY` must be valid for both the embedding and LLM calls.

---

## Key files explained

- app.py
  - Streamlit UI with sidebar describing the stack and available tools.
  - Tools: Consumer Complaint Generator, FIR Draft Generator, RTI Application Generator.
  - Chat flow: collects user question and shows LLM response + referenced sources.

- rag.py
  - Loads `domain_tone.txt` (tone / instructions).
  - Uses `GoogleGenerativeAIEmbeddings` to match query context via FAISS retriever (k=6).
  - Builds a system prompt combining the tone guide and retrieved context and calls the generative LLM.
  - detect_emergency() scans for crisis keywords and appends emergency contact info.

- build_index.py
  - Uses langchain DirectoryLoader and text splitter to chunk `data/` files.
  - Generates embeddings and saves FAISS vector DB to `vectorstore/`.

- data/*.txt
  - Domain-specific legal text files used as the knowledge base (consumer.txt, cybercrime.txt, family.txt, etc.).

- domain_tone.txt
  - Tone and response guidance applied to all prompts to keep outputs appropriate & consistent.

---

## Architecture (visual)

![Architecture Diagram](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/Docs/Architechture_LegalBot.png)

---

## Screenshots (UI highlights)
Click or view these to see the UI and example flows.

- Main UI / chat and sidebar
  ![UI screenshot 1](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/ScreenShots/Screenshot%202026-08-10%20121150.png)

- Consumer Complaint Generator (form view)
  ![Consumer Complaint Generator](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/ScreenShots/Screenshot%202026-08-10%20121200.png)

- FIR Draft Generator (form & output)
  ![FIR Draft Generator](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/ScreenShots/Screenshot%202026-08-10%20121234.png)

- RTI Application Generator
  ![RTI Application Generator](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/ScreenShots/Screenshot%202026-08-10%20121412.png)

- Chat response + sources panel
  ![Chat response](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/ScreenShots/Screenshot%202026-08-10%20121601.png)

- Tools dropdown & info
  ![Tools & info](https://raw.githubusercontent.com/arushsingh0604/LegalBot_RAG/main/ScreenShots/Screenshot%202026-08-10%20121645.png)

(These images are included in the repository under `ScreenShots/`.)

---

## Example user flows

1. Chat question (general)
   - User types: "What steps should I take if my consumer electronics product is not working after warranty?"
   - App: retrieves relevant passages from `consumer.txt`, composes an overview, rights, recommended steps, documents required, and a disclaimer. Sources (which `data/*.txt` files were used) are shown below the answer.

2. Generate a complaint
   - User selects "Consumer Complaint Generator", fills product, purchase date, issue, seller contacted, requested resolution.
   - App: builds a prompt, calls `ask_legalbot()` and returns a formatted complaint draft ready to copy-paste.

3. Emergency detection
   - If user query contains words like "suicide", "rape", "domestic violence", the app appends emergency contact information (Police: 112, Women Helpline: 181, Cyber Crime: 1930, Child Helpline: 1098) to the response.

---

## How it works (technical summary)
- Retrieval: FAISS vectorstore stores embeddings of chunked text from `data/`. The retriever returns the top-k context chunks for a query.
- Prompting: The prompt concatenates `domain_tone.txt`, retrieved context, the user's question, and explicit instructions (format headers, length, and safety constraints).
- Generation: A Google Gemini chat model is invoked with temperature=0.2 to produce a consistent, factual, and conservative reply.
- Post-processing: Sources are extracted from the metadata of retrieved documents; emergency keywords are checked; final string + sources returned to the UI.

Important function names:
- ask_legalbot(question) — main entry point used by app.py (calls retriever, LLM).
- detect_emergency(question) — checks for crisis keywords and appends emergency guidance.

---

## Environment variables / secrets
- GOOGLE_API_KEY — required and used by both embeddings and LLM calls. Keep it secret and do not commit it to the repo. Put it in `.env` (local only).

---

## Testing & evaluation
- The `evaluation/` folder contains assets for manual testing and evaluation of responses; run manual checks for each tool (Complaint, FIR, RTI).
- Evaluate the model for:
  - Factual consistency vs. retrieved context (avoid hallucination).
  - Formatting of generated documents (are headings present, is content professional?).
  - Safety/emergency handling.

---

## Limitations & risks
- Not a substitute for professional legal advice. Always show the disclaimer prominently.
- The system relies on the quality and coverage of `data/*.txt`. Absent or outdated legal text will cause incomplete answers.
- Google model API costs and rate limits apply.
- The prompt explicitly instructs to "Use ONLY the information available in the knowledge base"; however, the LLM can still hallucinate — close monitoring and guardrails are recommended.
- No user authentication, logging, or private data handling is implemented. Do not deploy this as a production legal service.

---

## Suggested next steps / improvements
- Add automated unit / integration tests around prompt outputs and emergency detection.
- Add CI to run a smoke test of `build_index.py` + sample query to ensure vectorstore loads.
- Add pagination or chunk attribution in UI so users can see the exact passage used as a source.
- Add rate-limiting, request logging, and a usage dashboard if used by multiple users.
- Implement input sanitization and more robust safety filters (PII redaction, explicit refusal scenarios).
- Consider switching to an LLM with streaming support for faster UI response.

---

## Credits
- Project authored by the repository owner.
- Built with LangChain, FAISS, Google Generative AI, and Streamlit.

---

## Try asking
- "Where in the repository is the prompt template that controls the model's tone and instructions?"
- "If I update data/family.txt, which file(s) must I run to refresh the vectorstore for the app?"
- "How can I change the FAISS retriever's returned 'k' value to show more or fewer context documents?"

---
