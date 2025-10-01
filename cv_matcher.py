import streamlit as st
from google import genai
from google.genai.errors import APIError
from pypdf import PdfReader

# Konfigurasi Gemini API


try:
    client = genai.Client()
except Exception:
    st.error("Gagal menginisialisasi klien Gemini. Pastikan kredensial API sudah benar.")
    st.stop()

MODEL_NAME = "gemini-2.5-flash"

def get_match_analyze(job_require, cv_text):

    system_instruction = (
        "You are an HR Analyst who is skilled at matching "
        "CV qualifications with job requirements. Provide your analysis results in a structured Markdown format "
        "based on the following instructions:"
    )

    prompt = f"""
        Given the following job requirements and CV, analyze how well the CV matches the job requirements.
      
        ### 1. Job Requirements
        {job_require}

        ### 2. CV
        {cv_text}
        
        Output:
        1. **MATCH SCORE:** Provide a match score as a percentage (Example: 85%).
        2. **STRENGTHS ANALYSIS:** List 3-5 specific points from the CV that are *highly compatible* with the Job Requirements.
        3. **WEAKNESS ANALYSIS:** List 3-5 specific points that are *less suitable* or *absent* in the CV but are required by the Job Requirements.
        4. **CV IMPROVEMENT SUGGESTIONS:** Provide 3-5 specific suggestions that job seekers can implement to improve their CVs to better match this job.
    """

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config={"system_instruction": system_instruction}
        )
        return response.text
    except APIError as e:
        return f"Error from Gemini API: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"
    
def extract_text_from_pdf(file):
    if file.type == "application/pdf":
       try:
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
       except Exception as e:
           st.error(f'Error reading PDF file: {e}')
           return None
    else:
        st.warning("Unsupported file type. Please upload a PDF file.")
        return None 
    
# Streamlit APP
st.set_page_config(
    page_title="Gemini CV Matcher",
    layout="wide"
)

st.title("CV Matcher with Gemini-2.5-Flash")
st.markdown("Application to analyze the compatibility between job requirements and CVs using Gemini-2.5-Flash.")

# Membuat kolom untuk input
col1, col2 = st.columns(2)

with col1:
    st.header("Job Requirements")
    job_require_input = st.text_area(
        "Enter the job requirements here:",
        height=350,
        placeholder="e.g., Experience in Python, Machine Learning, Data Analysis..."
    )

with col2:
    st.header("Upload CV (PDF)")
    upload_file = st.file_uploader(
        "Upload your CV in PDF format:",
        type=["pdf"],
        accept_multiple_files=False
    )
    # Ekstrak teks dari file PDF yang diunggah
    cv_text_input = None

    if upload_file is not None:
        with st.spinner(f'Extracting text from {upload_file.name}...'):
            cv_text_input = extract_text_from_pdf(upload_file)
            if cv_text_input:
                st.success("Text extracted successfully!")
                # Menampilkan pratinjau teks yang diekstrak
                st.expander("Preview Extracted CV Text").markdown(cv_text_input[:500] + "...")
            else:
                st.error("Failed to extract text from the uploaded PDF.")


# Tombol Proses Analisis
if st.button("Analyze Match", type="primary"):
    if not job_require_input or not cv_text_input:
        st.warning("Please provide both job requirements and upload a CV.")
    else:
        with st.spinner('Analyzing match...'):
            result = get_match_analyze(job_require_input, cv_text_input)
            st.header("Analysis Result")
            st.markdown(result)

st.divider()
st.caption("Powered by Google Gemini 2.5 Flash API")