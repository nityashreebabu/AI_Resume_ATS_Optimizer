# AI Resume ATS Optimizer

## Live Demo

🔗 [Try the App](https://airesumeatsoptimizer-hbnaxuwwqrenpuvappbgqco.streamlit.app/)

An AI-powered Resume ATS (Applicant Tracking System) Optimizer built using Streamlit and Machine Learning techniques. The application analyzes resumes against job descriptions, calculates a match score, identifies missing skills, and provides personalized learning and project recommendations to improve ATS compatibility.

## Features

* Upload resumes in PDF or DOCX format
* Paste any job description
* ATS match score calculation using TF-IDF and Cosine Similarity
* Skill gap analysis
* Categorized skill matching
* Missing skill detection
* Learning roadmap suggestions
* Project recommendations for missing skills
* Interactive Streamlit interface

## Tech Stack

* Python
* Streamlit
* Scikit-learn
* PyPDF2
* python-docx

## Project Structure

AI_Resume_ATS_Optimizer/

├── app.py

├── requirements.txt

├── README.md

├── LICENSE

├── .gitignore

└── screenshots/

## Installation

1. Clone the repository

```bash
git clone https://github.com/yourusername/AI_Resume_ATS_Optimizer.git
```

2. Navigate to the project directory

```bash
cd AI_Resume_ATS_Optimizer
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run the application

```bash
streamlit run app.py
```

## How It Works

The application extracts text from uploaded resumes and compares it with the provided job description using TF-IDF vectorization and cosine similarity. It then identifies skill gaps and suggests learning paths and projects to improve resume relevance.

## Future Improvements

* Support for more resume formats
* Industry-specific ATS scoring
* Keyword optimization suggestions
* Resume rewriting recommendations using LLMs
* Job-role-specific skill databases

## License

This project is licensed under the MIT License.
