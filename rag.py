import os
from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)

load_dotenv()

with open("domain_tone.txt", "r", encoding="utf-8") as f:
    TONE_GUIDE = f.read()

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

db = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = db.as_retriever(
    search_kwargs={"k":6}
)

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.2
)


def detect_emergency(question: str):
    emergency_keywords = [
        "suicide",
        "domestic violence",
        "rape",
        "murder",
        "child abuse",
        "kidnap",
        "kidnapping",
        "sexual assault",
        "emergency",
        "attack",
        "violence"
    ]

    q = question.lower()

    for word in emergency_keywords:
        if word in q:
            return True

    return False


def ask_legalbot(question):

    docs = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
{TONE_GUIDE}

====================================================

You are LegalBot, an AI-powered legal assistant designed to provide legal awareness for Indian citizens.

Use ONLY the information available in the knowledge base context below.

Do NOT invent laws, procedures, penalties, government authorities, or legal provisions that are not present in the context.

====================================================

Knowledge Base Context

{context}

====================================================

User Question

{question}

====================================================

Instructions

1. Answer in simple English that a non-lawyer can understand.

2. Use clear headings.

3. If enough information is available, structure your answer as follows:

## Overview

Provide a brief explanation of the legal issue.

## Legal Rights

Explain the rights available to the individual.

## Recommended Steps

Provide a numbered list of actions the user should take.

## Important Documents

Mention any documents or evidence that should be preserved.

## Relevant Authorities

Mention the relevant government department, police authority, tribunal, helpline, or official website if available in the knowledge base.

## Practical Tips

Provide useful advice to help avoid future legal issues.

## Disclaimer

State that the information is intended for general legal awareness only and is not a substitute for professional legal advice.

4. Use bullet points wherever appropriate.

5. Give detailed answers (approximately 300–500 words) whenever sufficient information is available.

6. If the answer is not available in the knowledge base, clearly state:

"I could not find sufficient information in my legal knowledge base to answer this question accurately."

Do not make assumptions or generate unsupported legal information.
"""

    response = llm.invoke(prompt)

    sources = []

    for doc in docs:
        source = os.path.basename(
            doc.metadata.get("source", "Unknown")
        )

        if source not in sources:
            sources.append(source)

    emergency = ""

    if detect_emergency(question):
        emergency = """

🚨 EMERGENCY

If you are in immediate danger, call

Police : 112

Women Helpline : 181

Cyber Crime : 1930

Child Helpline : 1098
"""

    return response.content + emergency, sources