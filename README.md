# AI Job Recommender & Resume Analyzer

This project is an AI-powered tool that analyzes a PDF resume and provides:
- Resume summary
- Skill gap analysis
- Career roadmap
- Job recommendations from LinkedIn and Naukri (via Apify)

The app is built using Streamlit, OpenAI, Google Gemini, Apify, and PyMuPDF.

## 🚀 How to Run

### 1. Install required packages

pip install -r requirements.txt

### 2. Create a `.env` file and add your API keys


OPENAI_API_KEY=your_openai_key
GEMINI_API_KEY=your_gemini_key
APIFY_API_TOKEN=your_apify_token
 
### 3. Start the Streamlit app

streamlit run app.py
