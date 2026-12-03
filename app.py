from google import genai
import streamlit as st
from pypdf import PdfReader

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CampusMate AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: #101827;
    color: white;
}
h1, h2, h3 {
    color: #A78BFA;
}
.stButton button {
    background-color: #7C3AED;
    color: white;
    border-radius: 10px;
    border: none;
}
.stTextInput input {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎓 CampusMate AI")
st.sidebar.write("Your Smart College Assistant")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "College Information", "AI Chatbot", "Notes Upload", "About"]
)

# ---------------- COLLEGE DATA ----------------
college_info = {
    "College": "Sagar Institute of Science and Technology (SISTec)",
    "Location": "Bhopal, Madhya Pradesh",
    "Courses": "B.Tech, MBA, M.Tech and other programs",
    "Branches": "Computer Science, AI & Data Science, Mechanical, Civil, Electronics",
    "Website": "https://www.sistec.ac.in"
}

faqs = {
    "Where is SISTec located?":
        "SISTec is located in Bhopal, Madhya Pradesh.",

    "Which courses are available?":
        "SISTec offers engineering and management programs. Check the official website for current details.",

    "What is AI and Data Science?":
        "AI and Data Science is a field that focuses on artificial intelligence, data analysis and machine learning.",

    "Where can I find college information?":
        "Visit the official SISTec website: https://www.sistec.ac.in"
}

# ---------------- HOME PAGE ----------------
if page == "Home":

    st.title("🎓 Welcome to CampusMate AI")

    st.subheader("Your Smart College Assistant")

    st.write(
        "CampusMate AI helps students find college information, "
        "explore courses and get answers to common questions."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Platform", "Student Help")

    with col2:
        st.metric("Features", "5")

    with col3:
        st.metric("Assistant", "AI Ready")

    st.subheader("✨ What can you do?")

    st.write("📚 Explore college information")
    st.write("🤖 Ask questions in the chatbot")
    st.write("📝 Upload study notes")
    st.write("❓ Find answers to FAQs")

# ---------------- COLLEGE INFORMATION ----------------
elif page == "College Information":

    st.title("🏫 College Information")

    for key, value in college_info.items():
        st.markdown(f"### {key}")
        st.write(value)

    st.markdown(
        "[Visit Official College Website](https://www.sistec.ac.in)"
    )

# ---------------- AI CHATBOT ----------------
elif page == "AI Chatbot":

    st.title("🤖 CampusMate AI Chatbot")
    st.write("Ask me anything!")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Ask your question here...")

    if question:
        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.write(question)

        try:
            api_key = st.secrets["GOOGLE_API_KEY"]
            client = genai.Client(api_key=api_key)

            with st.chat_message("assistant"):
                with st.spinner("CampusMate is thinking..."):
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=question
                    )

                    answer = response.text
                    st.write(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as e:
            st.error(f"Error: {e}")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


elif page == "Notes Upload":

    st.title("📚 Upload Your Notes")

    st.write("Upload PDF notes to keep them ready for study.")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file:
        st.success("PDF uploaded successfully!")
        st.write("File Name:", uploaded_file.name)
        st.write("File Size:", uploaded_file.size, "bytes")

        try:
            pdf_reader = PdfReader(uploaded_file)

            pdf_text = ""

            for page_num, pdf_page in enumerate(pdf_reader.pages):
                pdf_text += pdf_page.extract_text() or ""

            if pdf_text.strip():
                st.success("PDF text read successfully!")

                if st.button("Summarize My Notes"):
                    api_key = st.secrets["GOOGLE_API_KEY"]
                    client = genai.Client(api_key=api_key)

                    with st.spinner("Reading your notes..."):
                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents="Summarize these study notes in easy English:\n\n" + pdf_text[:20000]
                        )

                    st.subheader("📚 Notes Summary")
                    st.write(response.text)

                language = st.selectbox(
                    "Choose explanation language",
                    ["Hindi", "Easy English", "Hinglish"]
                )

                question = st.text_input("What do you want to understand from these notes?")

                if st.button("Explain My Topic"):
                    if question:
                        api_key = st.secrets["GOOGLE_API_KEY"]
                        client = genai.Client(api_key=api_key)

                        with st.spinner("Explaining your topic..."):
                            response = client.models.generate_content(
                                model="gemini-3.5-flash-lite",
                                contents=f"Using these notes, explain '{question}' in {language} with simple examples:\n\n{pdf_text[:20000]}"
                            )

                        st.subheader("💡 Explanation")
                        st.write(response.text)
                    else:
                        st.warning("Please enter a topic first.")

            else:
                st.warning("No readable text found in this PDF.")

        except Exception as e:
            st.error(f"PDF Error: {e}")


# ---------------- ABOUT ----------------
elif page == "About":

    st.title("ℹ️ About CampusMate AI")

    st.write("""
    CampusMate AI is a student-focused college assistant project.

    Its main purpose is to make college information easier to access.

    Technologies Used:
    - Python
    - Streamlit
    - AI Integration (planned)
    - GitHub
    """)

    st.info("Developed as an AI & Data Science student project.")

# ---------------- FOOTER ----------------
st.divider()

st.caption("© 2026 CampusMate AI | Student Assistance Platform")
