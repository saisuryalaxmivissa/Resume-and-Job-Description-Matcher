# Resume and Job Description Matcher

A Python-based resume analysis application that extracts text from PDF resumes and compares the skills found in a resume against the skills identified in a job description using keyword matching.

## Features

- Upload resumes in PDF format.
- Extract text from uploaded PDF files.
- Identify predefined skills mentioned in resumes and job descriptions.
- Compare resume skills against job requirements.
- Calculate a resume-to-job skill match percentage.
- Display matched and missing skills.
- Generate a rule-based resume analysis summary.
- Handle invalid, encrypted, and scanned PDFs with appropriate messages.

## How It Works

1. The user uploads a resume in PDF format.
2. The application extracts text from the PDF using PyPDF2.
3. The application identifies skills from the job description using a predefined skill database.
4. It checks which of those skills are present in the resume.
5. It calculates a match percentage based on the number of matched skills and identified required skills.
6. The results are displayed through an interactive Streamlit interface.

**Matching Method:** The current version uses predefined skill keywords and rule-based matching. It does not use AI, NLP, or machine learning models.

## Tech Stack

- Python
- Streamlit
- PyPDF2

## Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Resume_analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Install dependencies

```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5. Run the application

```bash
.venv\Scripts\python.exe -m streamlit run app_web.py
```

The application will open in your browser.

## Future Improvements

- Expand the predefined skill database.
- Improve skill extraction and matching accuracy.
- Provide more detailed resume feedback.
- Support additional resume formats.
- Explore NLP-based skill extraction and semantic matching.

## Author

Created as a personal Python project to explore PDF processing, rule-based text matching, and interactive application development.