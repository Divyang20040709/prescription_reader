# 🏥 Prescription Analysis Chatbox - Gemini AI

A powerful and user-friendly application that leverages Google Gemini AI to analyze doctor prescriptions. Simply upload your prescription images, and the AI will extract medicine information, including uses, side effects, dosage, and interactions.

## ✨ Features

- **OCR Extraction**: Automatically reads handwritten or printed prescriptions.
- **Medicine Insights**: Provides detailed information on identified medications.
- **Multi-File Support**: Analyze multiple prescriptions at once.
- **User-Friendly UI**: A clean, modern interface built with Streamlit.
- **Safety First**: Includes clear medical disclaimers.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- A Google Gemini API Key

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd prescriptions_reader
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   Create a `.env` file in the root directory and add your API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

### Usage

Run the Streamlit application:
```bash
streamlit run prescription_reader.py
```

## ☁️ Deployment on Streamlit Cloud

To deploy this app on [Streamlit Cloud](https://streamlit.io/cloud):

1. **Push your code** to a GitHub repository (ensure `.env` is NOT pushed).
2. **Connect your repo** to Streamlit Cloud.
3. **Add your API Key** in the Streamlit Cloud dashboard:
   - Go to **Settings** > **Secrets**.
   - Add the following:
     ```toml
     GEMINI_API_KEY = "your_api_key_here"
     ```
4. **Deploy!**

## 🛡️ Disclaimer

This information is for educational purposes only. Always consult a doctor or pharmacist before taking any medication. The AI analysis may not be 100% accurate.

## 🛠️ Built With

- [Streamlit](https://streamlit.io/) - The fastest way to build and share data apps.
- [Google Gemini API](https://ai.google.dev/) - Next-generation AI from Google.
- [Python-Dotenv](https://github.com/theskumar/python-dotenv) - For environment variable management.
