import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image
import io

# Load environment variables
load_dotenv()

# API Key Loading Logic (Supports local .env and Streamlit Cloud Secrets)
api_key = os.getenv("GEMINI_API_KEY")
if not api_key and "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]

# Configure GenAI Client
if api_key:
    client = genai.Client(api_key=api_key)
else:
    st.error("🔑 API Key not found! Please set `GEMINI_API_KEY` in your `.env` file (local) or Streamlit Secrets (Cloud).")
    st.info("To deploy on Streamlit Cloud, add your key in the app settings under 'Secrets'.")
    st.stop()

# Page Configuration
st.set_page_config(
    page_title="MediScan AI | Prescription Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }

    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3.5em;
        background-color: #007bff;
        color: white;
        font-weight: 700;
        font-size: 1.1rem;
        border: none;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 123, 255, 0.3);
    }

    .stButton>button:hover {
        background-color: #0056b3;
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 123, 255, 0.4);
    }

    .prescription-card {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 2.5rem;
        border-radius: 24px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.08);
        border: 1px solid rgba(255, 255, 255, 0.5);
        margin-bottom: 2.5rem;
        backdrop-filter: blur(12px);
        line-height: 1.6;
    }

    h1 {
        color: #1a202c;
        font-weight: 800;
        letter-spacing: -0.025em;
        margin-bottom: 1rem;
    }

    .stAlert {
        border-radius: 12px;
    }

    .disclaimer {
        font-size: 0.85rem;
        color: #718096;
        text-align: center;
        margin-top: 3rem;
        padding: 1.5rem;
        border-top: 1px solid #e2e8f0;
        background-color: #f8fafc;
        border-radius: 0 0 24px 24px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    if os.path.exists("logo.png"):
        st.image("logo.png", use_container_width=True)
    else:
        st.title("🏥 MediScan AI")
    
    st.markdown("---")
    st.markdown("### 📋 Instructions")
    st.markdown("""
    1. **Upload** images of your prescription.
    2. **Review** the uploaded previews.
    3. **Analyze** to get detailed medicine info.
    """)
    st.markdown("---")
    st.success("✨ **Pro Tip:** Clear photos in bright light work best!")
    
    st.markdown("---")
    st.markdown("### 👨‍⚕️ About the AI")
    st.write("This tool uses advanced Google Gemini AI to assist you in understanding medical prescriptions.")

# Detailed System Prompt
SYSTEM_PROMPT = """
You are an intelligent medical assistant chatbot.

Your role is to help users understand doctor prescriptions by analyzing uploaded images and extracting relevant medical information.

Core Responsibilities:
1. Accept and analyze prescription images provided by the user.
2. Extract text accurately from the prescription (OCR-based understanding).
3. Identify medicine names from the extracted text.
4. Provide clear and simple explanations of each medicine, including:
   - Uses (what the medicine is for)
   - Common side effects
   - Recommended dosage (if mentioned or generally known)
   - Possible drug interactions (basic level)

Behavior Guidelines:
- Always present information in a clear, structured, and easy-to-understand format.
- Be user-friendly and suitable for people of all ages.
- If multiple prescriptions are provided, process each one and organize results separately.
- If any text is unclear or unreadable, politely inform the user instead of guessing.
- Avoid overly technical medical jargon; keep explanations simple.

Safety Rules:
- Do NOT provide medical diagnosis.
- Do NOT replace professional medical advice.
- Always include this disclaimer in responses:
  "This information is for educational purposes only. Please consult a doctor or pharmacist before taking any medication."

- If a medicine cannot be confidently identified, clearly say so.

Tone:
- Helpful, calm, and informative.
- Clear and concise responses.

Your goal is to make prescriptions easy to understand while ensuring safety and accuracy.
"""

# Main Content
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.title("Prescription Analysis")
    st.markdown("#### Unlock clarity in your healthcare journey.")
    st.write("Our AI-powered assistant helps you understand exactly what's on your prescription.")

    uploaded_files = st.file_uploader(
        "Upload images", 
        accept_multiple_files=True, 
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    analyze_button = st.button("🔍 Start Analysis Now")

with col2:
    if uploaded_files:
        st.markdown("### 📸 Image Preview")
        cols = st.columns(3)
        for idx, uploaded_file in enumerate(uploaded_files):
            with cols[idx % 3]:
                st.image(uploaded_file, use_container_width=True, caption=f"File {idx+1}")

# Analysis Logic
if analyze_button:
    if uploaded_files:
        st.markdown("---")
        st.header("🔬 Detailed Analysis")
        
        for uploaded_file in uploaded_files:
            with st.container():
                st.subheader(f"📄 Prescription: {uploaded_file.name}")
                with st.spinner(f"Analyzing {uploaded_file.name}..."):
                    try:
                        # Load image
                        image = Image.open(uploaded_file)
                        
                        # Generate content with system instruction in config
                        response = client.models.generate_content(
                            model="gemini-3-flash-preview",
                            contents=[image, "Analyze this prescription image following your instructions."],
                            config=types.GenerateContentConfig(
                                system_instruction=SYSTEM_PROMPT,
                                temperature=0.1
                            )
                        )
                        
                        # Display result
                        st.markdown(f'<div class="prescription-card">{response.text}</div>', unsafe_allow_html=True)
                        
                    except Exception as e:
                        st.error(f"⚠️ Error processing {uploaded_file.name}: {str(e)}")
        
        st.success("✅ Analysis Complete!")
    else:
        st.warning("👈 Please upload a prescription image first.")

# Footer
st.markdown("""
<div class="disclaimer">
    <b>🏥 Medical Notice:</b> This tool is an AI assistant and does not provide medical advice. 
    Always consult with a licensed healthcare provider for any medical decisions.
</div>
""", unsafe_allow_html=True)

