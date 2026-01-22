import streamlit as st
from processors.extractor import extract_from_pdf, extract_from_docx, encode_image
from models.provider import AIProvider
from fpdf import FPDF

st.set_page_config(page_title="JurisLens AI", page_icon="⚖️", layout="wide")


def check_password():
    if "password_correct" not in st.session_state:
        st.session_state.password_correct = False

    if st.session_state.password_correct:
        return True

    st.title("🔐 JurisLens Access")
    pwd = st.text_input("Enter Access Password", type="password")
    if st.button("Unlock"):
        if pwd == st.secrets["APP_PASSWORD"]:
            st.session_state.password_correct = True
            st.rerun()
        else:
            st.error("❌ Invalid password")
    return False


if not check_password():
    st.stop()

ai = AIProvider()


def load_prompt(filename):
    try:
        with open(f"prompts/{filename}", "r", encoding="utf-8") as f:
            return f.read()
    except:
        return ""


def create_pdf(text):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, txt=text.encode('latin-1', 'replace').decode('latin-1'))
    return pdf.output(dest='S').encode('latin-1')


st.title("⚖️ JurisLens: AI Legal Auditor")

with st.sidebar:
    st.header("Settings")
    st.info("Supported: PDF, DOCX, JPG, PNG")
    if st.button("Clear Session"):
        st.session_state.clear()
        st.rerun()

uploaded_file = st.file_uploader("Upload contract", type=["pdf", "docx", "jpg", "jpeg", "png"])

if uploaded_file:
    if "doc_text" not in st.session_state:
        with st.spinner("⏳ Extracting text..."):
            file_type = uploaded_file.type
            if "image" in file_type:
                img_base_64 = encode_image(uploaded_file)
                st.session_state.doc_text = ai.analyze(load_prompt("vision_ocr.txt"), img_base_64, is_vision=True)
            elif "pdf" in file_type:
                st.session_state.doc_text = extract_from_pdf(uploaded_file)
            else:
                st.session_state.doc_text = extract_from_docx(uploaded_file)

    if "doc_text" in st.session_state:
        text = st.session_state.doc_text
        st.success("✅ Document Ready")

        tab1, tab2, tab3, tab4 = st.tabs(["📊 Summary", "🚩 Risk Audit", "💬 Chat with Doc", "📝 Raw Text"])

        with tab1:
            if st.button("Generate Summary Table"):
                with st.spinner("Processing..."):
                    res = ai.analyze(load_prompt("extract.txt"), text)
                    st.session_state.summary = res

            if "summary" in st.session_state:
                st.markdown(st.session_state.summary)

        with tab2:
            if st.button("Run Risk Audit"):
                with st.spinner("Searching for Red Flags..."):
                    res = ai.analyze(load_prompt("audit.txt"), text)
                    st.session_state.risks = res

            if "risks" in st.session_state:
                st.warning(st.session_state.risks)
                st.download_button("Download Report (TXT)", st.session_state.risks, file_name="audit_report.txt")

        with tab3:
            st.subheader("Ask questions about this contract")
            user_q = st.text_input("Example: Is there a penalty for late payment?")
            if user_q:
                with st.spinner("Thinking..."):
                    answer = ai.analyze(f"Context: {text}\n\nQuestion: {user_q}",
                                        "Answer briefly and legally accurately.")
                    st.info(answer)

        with tab4:
            st.text_area("Content", text, height=400)
else:
    st.info("Waiting for file...")