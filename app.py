import streamlit as st
from rag import ask_legalbot

st.set_page_config(
    page_title="LegalBot",
    page_icon="⚖️",
    layout="wide"
)

st.title("LegalBot")
st.markdown("### AI-Powered Legal Assistant for Indian Citizens")

st.markdown("""
Welcome to **LegalBot**, an AI-powered legal assistant that provides general legal guidance using **Retrieval-Augmented Generation (RAG)** with **Google Gemini**.

You can ask questions related to:

- Consumer Protection
- Cyber Crime
- Property Law
- Family Law
- Employment Law
- Police & FIR
- Women & Child Safety
- Senior Citizens
- Right to Information (RTI)
- MSME
""")

with st.sidebar:

    st.title("LegalBot")

    st.markdown("---")

    st.subheader("Technology Stack")

    st.markdown("""
**Backend**
- Python 3.11
- LangChain
- Google Gemini API
- FAISS Vector Database

**Frontend**
- Streamlit

**AI Components**
- Google Gemini Large Language Model
- Google Gemini Embedding Model
- Retrieval-Augmented Generation (RAG)

**Utilities**
- python-dotenv
""")

    st.markdown("---")

    st.subheader("Supported Legal Domains")

    st.markdown("""
- Consumer Protection
- Cyber Crime
- Property Law
- Family Law
- Employment Law
- Police & FIR
- Women & Child Safety
- Senior Citizens
- Right to Information (RTI)
- MSME
""")

    st.markdown("---")

    st.subheader("Legal Tools")

    tool = st.selectbox(
       "Choose a Tool",
     [
        "None",
        "Consumer Complaint Generator",
        "FIR Draft Generator",
        "RTI Application Generator"
     ]
)

    st.markdown("---")

    st.info(
        "LegalBot provides general legal guidance for educational purposes only and should not be considered a substitute for professional legal advice."
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if tool == "Consumer Complaint Generator":

    st.header("Consumer Complaint Generator")

    st.write(
        "Answer the following questions to generate a formal consumer complaint."
    )

    product = st.text_input("Product / Service")

    purchase_date = st.date_input("Purchase Date")

    issue = st.text_area("Describe the Issue")

    seller_contacted = st.selectbox(
        "Have you contacted the seller?",
        [
            "Yes",
            "No"
        ]
    )

    resolution = st.selectbox(
        "Preferred Resolution",
        [
            "Replacement",
            "Refund",
            "Repair",
            "Compensation"
        ]
    )

    if st.button("Generate Complaint Draft"):

        if not product or not issue:
            st.error("Please fill in all required fields.")
        else:

            prompt = f"""
    You are LegalBot.

    Generate a professional consumer complaint using the information below.

    Product / Service:
    {product}

    Purchase Date:
    {purchase_date}

    Issue:
    {issue}

    Seller Contacted:
    {seller_contacted}

    Requested Resolution:
    {resolution}

    Your response must contain:

    ## Summary of Complaint

    ## Consumer Rights

    ## Recommended Next Steps

    ## Documents Required

    ## Formal Consumer Complaint Draft

    The complaint should be written in a professional format suitable for submission to the seller or the Consumer Commission.

    Finish with a short legal disclaimer.
    """

        with st.spinner("Generating Complaint Draft..."):

            answer, sources = ask_legalbot(prompt)

        st.success("Consumer Complaint Draft Generated Successfully")

        st.markdown(answer)

        st.markdown("---")

        st.subheader("Sources Referenced")

        for source in sources:
            st.write(f"• {source}")



elif tool == "FIR Draft Generator":

    st.header("FIR Draft Generator")

    st.write(
        "Answer the following questions to generate a structured FIR draft."
    )

    incident_type = st.text_input("Type of Incident")

    incident_date = st.date_input("Date of Incident")

    incident_location = st.text_input("Location of Incident")

    incident_description = st.text_area("Describe What Happened")

    evidence = st.selectbox(
        "Do you have any evidence?",
        [
            "Yes",
            "No"
        ]
    )

    if st.button("Generate FIR Draft"):

        if (
        not incident_type
        or not incident_location
        or not incident_description
    ):
            st.error("Please fill in all required fields.")
        else:

            prompt = f"""
    You are LegalBot.

    Generate a structured FIR draft using the following details.

    Incident Type:
    {incident_type}

    Incident Date:
    {incident_date}

    Incident Location:
    {incident_location}

    Incident Description:
    {incident_description}

    Evidence Available:
    {evidence}

    Your response must include:

    ## Incident Summary

    ## Whether an FIR should be filed

    ## Immediate Steps

    ## Documents / Evidence Required

    ## Formal FIR Draft

    The FIR draft should be written in a professional format suitable for submission at a police station.

    Finish with a short legal disclaimer.
    """

        with st.spinner("Generating FIR Draft..."):

            answer, sources = ask_legalbot(prompt)

        st.success("FIR Draft Generated Successfully")

        st.markdown(answer)

        st.markdown("---")

        st.subheader("Sources Referenced")

        for source in sources:
            st.write(f"• {source}")

elif tool == "RTI Application Generator":

    st.header("RTI Application Generator")

    st.write(
        "Answer the following questions to generate an RTI application."
    )

    department = st.text_input("Public Authority / Department")

    information = st.text_area("Information Requested")

    purpose = st.text_area("Reason (Optional)")

    applicant = st.text_input("Applicant Name")

    address = st.text_area("Applicant Address")

    if st.button("Generate RTI Application"):

        if not department or not information or not applicant or not address:

            st.error("Please fill in all required fields.")

        else:

            prompt = f"""
You are LegalBot.

Generate a formal RTI Application.

Public Authority:
{department}

Information Requested:
{information}

Reason:
{purpose}

Applicant Name:
{applicant}

Applicant Address:
{address}

The response must include:

## Application Summary

## Relevant RTI Rights

## Documents Required

## Formal RTI Application

The RTI application should be professionally written and ready for submission to the concerned Public Information Officer.

Finish with a short educational disclaimer.
"""

            with st.spinner("Preparing RTI Application..."):

                answer, sources = ask_legalbot(prompt)

            st.success("RTI Application Generated Successfully")

            st.markdown(answer)

            st.markdown("---")

            st.subheader("Sources Referenced")

            for source in sources:
                st.write(f"• {source}")

elif tool == "None":

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask your legal question...")

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.spinner("Analyzing legal knowledge..."):

            answer, sources = ask_legalbot(question)

        with st.chat_message("assistant"):

            st.markdown(answer)

            st.markdown("---")

            st.subheader("Sources Referenced")

            for source in sources:
                st.write(f"• {source}")

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

st.markdown("---")

st.caption(
    "Educational Project | LegalBot uses Retrieval-Augmented Generation (RAG) with Google Gemini and a FAISS vector database to provide general legal guidance based on its knowledge base. Responses are intended for educational purposes only and should not be treated as professional legal advice."
)