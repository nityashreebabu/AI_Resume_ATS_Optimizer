import utils.session
import streamlit as st
import re
import PyPDF2
import docx

from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="🔥 AI Resume ATS Optimizer", layout="wide")
st.title("🔥 AI Resume ATS Optimizer (Industry Smart Version)")

uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])
jd_text = st.text_area("Paste Job Description Here")
analyze = st.button("Analyze Resume")

# ---------------- TEXT EXTRACTION ----------------
def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted
        return text

    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = docx.Document(uploaded_file)
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text

# ---------------- MATCH SCORE ----------------
def calculate_match(resume, jd):
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume, jd])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])
    return round(similarity[0][0] * 100, 2)

# ---------------- STRUCTURED SKILL DATABASE ----------------
skill_categories = {
    "Programming & Frameworks": ["python", "pytorch", "tensorflow", "sql"],
    "Machine Learning & AI": ["machine learning", "deep learning", "nlp",
                              "transformer", "bert", "mlops",
                              "tokenization", "sentiment analysis"],
    "Cloud & Deployment": ["aws", "azure", "pipelines"]
}

# ---------------- SKILL PROJECT SUGGESTIONS ----------------
skill_projects = {
    "nlp": {"learn":["Text preprocessing","Sentiment analysis","BERT models"],
            "projects":["Sentiment Analysis on Twitter Data","Chatbot using Transformers"]},
    "pytorch": {"learn":["PyTorch basics","Neural network training","CNNs and RNNs"],
                "projects":["Image Classification with PyTorch","Text Classification with RNN"]},
    "tensorflow": {"learn":["TensorFlow basics","Keras API","Deploy ML models"],
                   "projects":["MNIST Digit Recognition","Stock Price Prediction using LSTM"]},
    "mlops": {"learn":["ML pipeline design","CI/CD for ML","Model versioning"],
              "projects":["Deploy ML model on cloud","Automated retraining pipeline"]},
    "aws": {"learn":["EC2 basics","S3 storage","Deploy ML models on AWS"],
            "projects":["Deploy a Flask ML app on AWS","Use S3 to store dataset and model"]},
    "azure": {"learn":["Azure ML basics","Model deployment","Data pipelines"],
              "projects":["Deploy ML model on Azure","Automate dataset ingestion on Azure"]},
    "sql": {"learn":["SQL queries","Database design","Joins and aggregations"],
            "projects":["Build a mini database with queries","Analyze datasets with SQL"]},
    "transformer": {"learn":["Transformer architecture","Attention mechanism","Fine-tuning models"],
                    "projects":["Text classification using Transformer models","Named Entity Recognition"]},
    "bert": {"learn":["Pre-trained BERT models","Fine-tuning for NLP tasks"],
             "projects":["Sentiment analysis with BERT","Question-answering system using BERT"]},
    "tokenization": {"learn":["Word and subword tokenization","Handling sequences in NLP"],
                     "projects":["Custom tokenizer for text data","Compare tokenizers for NLP tasks"]},
    "sentiment analysis": {"learn":["Sentiment scoring","Preprocessing text","Using ML models for sentiment"],
                           "projects":["Twitter sentiment analysis","Product review sentiment classifier"]},
    "pipelines": {"learn":["Building ML pipelines","ETL processes","Data transformation"],
                  "projects":["Automated ML pipeline for model training","Data cleaning pipeline"]}
}

# ---------------- MAIN LOGIC ----------------
if analyze:
    if uploaded_file and jd_text:

        resume_text = extract_text_from_file(uploaded_file)
        resume_lower = resume_text.lower()
        jd_lower = jd_text.lower()

        # Match score
        match_score = calculate_match(resume_text, jd_text)
        bonus = 0
        for cat, skills in skill_categories.items():
            for skill in skills:
                if skill in resume_lower and skill in jd_lower:
                    bonus += 3
        match_score = min(match_score + bonus, 100)

        # ---------------- TOP LAYOUT ----------------
        col1, col2 = st.columns([1,2])

        # -------- LEFT COLUMN: MATCH SCORE + SKILL GAP --------
        with col1:
            st.subheader("📊 Match Score")
            st.progress(int(match_score))
            st.markdown(f"<h3 style='color:green'>{match_score}% match</h3>", unsafe_allow_html=True)

            st.subheader("🧠 Skill Gap Analysis")

            already_have = []
            missing_skills = []

            for category, skills in skill_categories.items():
                for skill in skills:
                    if skill in jd_lower:
                        if skill in resume_lower:
                            already_have.append(skill.title())
                        else:
                            missing_skills.append(skill.title())

            col_have, col_missing = st.columns(2)

            with col_have:
                st.markdown("**✅ Already Have Skills**", unsafe_allow_html=True)
                if already_have:
                    for skill in already_have:
                        st.markdown(
                            f"<span style='background-color:#4CAF50;color:white;padding:6px 12px;margin:2px;border-radius:15px;display:inline-block'>{skill}</span>",
                            unsafe_allow_html=True
                        )
                else:
                    st.write("None")

            with col_missing:
                st.markdown("**❌ Missing Skills**", unsafe_allow_html=True)
                if missing_skills:
                    for skill in missing_skills:
                        st.markdown(
                            f"<span style='background-color:#f44336;color:white;padding:6px 12px;margin:2px;border-radius:15px;display:inline-block'>{skill}</span>",
                            unsafe_allow_html=True
                        )
                else:
                    st.write("None")

        # -------- RIGHT COLUMN: IMPROVEMENT SUGGESTIONS --------
        with col2:
            st.subheader("📌 Improvement Suggestions")
            for category, skills in skill_categories.items():
                missing_skills_cat = [s for s in skills if s in jd_lower and s not in resume_lower]
                if missing_skills_cat:
                    with st.expander(f"🔹 {category} - {len(missing_skills_cat)} skills to learn"):
                        for skill in missing_skills_cat:
                            st.markdown(f"### {skill.title()}")
                            if skill in skill_projects:
                                learn_items = skill_projects[skill]["learn"]
                                proj_items = skill_projects[skill]["projects"]

                                st.markdown("**Skills to Learn:**")
                                for item in learn_items:
                                    st.markdown(f"- {item}")

                                st.markdown("**Projects to Try:**")
                                for proj in proj_items:
                                    st.markdown(f"- {proj}")
                            else:
                                st.write("Learn this skill and add a relevant project.")

    else:
        st.warning("Please upload resume and paste job description.")