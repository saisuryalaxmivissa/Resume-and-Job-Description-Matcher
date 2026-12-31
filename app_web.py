import streamlit as st
import PyPDF2
st.set_page_config(
    page_title="Resume and Job Description Matcher",
    page_icon="📄",
    layout="wide"
)

# -------------------------------
# Skill Database
# -------------------------------
SKILLS_DB = [
    "python", "java", "c++", "html", "css", "javascript",
    "sql", "machine learning", "data analysis",
    "communication", "teamwork"
]

# -------------------------------
# PDF Text Extraction
# -------------------------------
def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)

    if reader.is_encrypted:
        raise ValueError("This PDF is password-protected. Please upload an unlocked PDF.")

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    if not text.strip():
        raise ValueError(
            "No readable text was found. Please upload a text-based PDF."
        )

    return text.lower()
# -------------------------------
# Resume Analysis Function
# -------------------------------
import re


def contains_skill(text, skill):
    pattern = rf"(?<![a-z0-9]){re.escape(skill)}(?![a-z0-9])"
    return bool(re.search(pattern, text.lower()))


def analyze_resume(resume_text, job_description):

    required_skills = [
        skill for skill in SKILLS_DB
        if contains_skill(job_description, skill)
    ]

    found_skills = [
        skill for skill in required_skills
        if contains_skill(resume_text, skill)
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in found_skills
    ]

    score = (
        round((len(found_skills) / len(required_skills)) * 100, 2)
        if required_skills else 0
    )

    return found_skills, missing_skills, score, required_skills

# -------------------------------
# STREAMLIT UI
# -------------------------------
def generate_resume_summary(score, skills, missing):
    if score >= 70:
        level = "strong"
    elif score >= 40:
        level = "moderate"
    else:
        level = "weak"

    summary = f"This resume shows a {level} match with the job description. "

    if skills:
        summary += "It highlights key skills such as " + ", ".join(skills[:5]) + ". "

    if missing:
        summary += "However, it is missing important skills like " + ", ".join(missing[:5]) + "."

    return summary


# -------------------------------
# REDESIGNED STREAMLIT UI
# -------------------------------

st.markdown("""

<style>

/* Main canvas */
.stApp {
    background: #101410;
    color: #F0E8CE;
}

.block-container {
    max-width: 1150px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

/* Hero section */
.hero {
    padding: 25px 0 35px 0;
}

.eyebrow {
    color: #D9BB58;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    color: #F0E8CE;
    font-size: 43px;
    font-weight: 750;
    letter-spacing: -1.5px;
    margin: 12px 0 8px 0;
}

.hero p {
    color: #A8B49F;
    font-size: 16px;
    max-width: 650px;
    line-height: 1.7;
}

/* Section labels */
.section-label {
    color: #D9BB58;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

/* Headings */
h1, h2, h3, h4 {
    color: #F0E8CE;
}

/* Job description */
div[data-testid="stTextArea"] textarea {
    background: #17251B !important;
    color: #F0E8CE !important;
    border: 1px solid #34452F !important;
    border-radius: 10px !important;
    min-height: 260px;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #A8B49F !important;
    opacity: 1;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 1px solid #D9BB58 !important;
    box-shadow: 0 0 0 2px #34452F !important;
}

/* Resume uploader */
div[data-testid="stFileUploader"] {
    background: transparent !important;
    border: none !important;
    padding: 0;
}

div[data-testid="stFileUploader"]
section[data-testid="stFileUploaderDropzone"] {
    background: #17251B !important;
    border: 1px dashed #527A45 !important;
    border-radius: 12px !important;
    box-shadow: none !important;
}

div[data-testid="stFileUploader"] label,
div[data-testid="stFileUploader"] small,
div[data-testid="stFileUploader"] span {
    color: #F0E8CE !important;
}

/* Upload button */
div[data-testid="stFileUploader"]
section[data-testid="stFileUploaderDropzone"] button {
    background: #D9BB58 !important;
    color: #101410 !important;
    border: 1px solid #D9BB58 !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    box-shadow: none !important;
}

div[data-testid="stFileUploader"]
section[data-testid="stFileUploaderDropzone"] button * {
    color: #101410 !important;
}

div[data-testid="stFileUploader"]
section[data-testid="stFileUploaderDropzone"] button:hover {
    background: #E8CE78 !important;
    border-color: #E8CE78 !important;
}
/* Uploaded PDF file chip */
div.stFileChip {
    background: #203B2A !important;
    background-color: #203B2A !important;
    border: 1px solid #527A45 !important;
    border-radius: 10px !important;
    color: #F0E8CE !important;
}

div.stFileChip * {
    color: #F0E8CE !important;
}

div.stFileChip svg {
    color: #D9BB58 !important;
}
/* Upload help icon */
div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"],
div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"] button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"] svg {
    color: #D9BB58 !important;
    stroke: #D9BB58 !important;
    fill: none !important;
}

/* Primary action */
div[data-testid="stFormSubmitButton"] button {
    background: #315D38 !important;
    color: #F0E8CE !important;
    border: 1px solid #527A45 !important;
    border-radius: 9px;
    padding: 12px 25px;
    font-weight: 650;
    width: 100%;
    transition: all 0.2s ease;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #416F46 !important;
    border-color: #D9BB58 !important;
    color: #FFFFFF !important;
}

/* Results */
.result-heading {
    color: #F0E8CE;
    font-size: 25px;
    font-weight: 700;
    margin-top: 35px;
    margin-bottom: 20px;
}

.score-number {
    color: #D9BB58;
    font-size: 48px;
    font-weight: 750;
}

/* Matched skills */
.skill-found {
    display: inline-block;
    color: #D8E8D0;
    background: #203B2A;
    border: 1px solid #527A45;
    padding: 7px 13px;
    border-radius: 20px;
    margin: 4px;
    font-size: 13px;
}

/* Missing skills */
.skill-missing {
    display: inline-block;
    color: #F0D5C8;
    background: #39251F;
    border: 1px solid #80513D;
    padding: 7px 13px;
    border-radius: 20px;
    margin: 4px;
    font-size: 13px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: transparent;
    border: none;
    padding: 8px 0;
}

div[data-testid="stMetric"] label {
    color: #A8B49F;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #F0E8CE;
}

/* Resume match progress bar */
div[data-testid="stProgressBarTrack"] {
    background-color: #26362A !important;
    background-image: none !important;
    border: none !important;
    border-radius: 20px !important;
    overflow: hidden !important;
}

div[data-testid="stProgressBarTrack"] > div {
    background-color: #D9BB58 !important;
    background-image: none !important;
    border: none !important;
    border-radius: 20px !important;
}
/* Dividers */
hr {
    border-color: #34452F;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 10px;
}
/* Streamlit top header */
header[data-testid="stHeader"] {
    background: #101410 !important;
}

/* Streamlit toolbar */
div[data-testid="stToolbar"] {
    background: #101410 !important;
}

/* Top decoration */
div[data-testid="stDecoration"] {
    background: #101410 !important;
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero">
    <div class="eyebrow">YOUR CAREER, REFINED</div>
    <h1>Resume and Job Description Matching System<span style="color:#D9BB58;">.</span></h1>
    <p>
        Understand how your resume aligns with your next opportunity.
        Discover skill gaps and get actionable insights before you apply.
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()


# INPUT WORKSPACE
st.markdown(
    '<div class="section-label">01 / YOUR INPUTS</div>',
    unsafe_allow_html=True
)

with st.form("resume_analysis_form"):

    st.subheader("Job description")

    st.caption(
        "Paste the job posting below. We'll identify the skills "
        "the employer is looking for."
    )

    job_desc = st.text_area(
        "Job description",
        height=260,
        placeholder=(
            "Paste the complete job description here...\n\n"
            "Include the role requirements, technical skills, "
            "qualifications and responsibilities."
        ),
        label_visibility="collapsed"
    )

    st.divider()

    st.subheader("Your resume")

    st.caption(
        "Upload your resume as a text-based PDF for the best results."
    )

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["pdf"],
        help="PDF files only."
    )

    st.write("")

    analyze_clicked = st.form_submit_button(
        " Analyse My Resume ",
        use_container_width=True
    )


# ANALYSIS
if analyze_clicked:

    if not job_desc.strip():
        st.warning("Please paste a job description before continuing.")

    elif not uploaded_file:
        st.warning("Please upload your resume before continuing.")

    else:
        with st.spinner("Analysing your resume..."):

            try:
                resume_text = extract_text_from_pdf(uploaded_file)

                skills, missing, score, required = analyze_resume(
                    resume_text, job_desc
                )

                if not required:
                    st.warning(
                        "We couldn't identify any recognised skills "
                        "in this job description. Please include more "
                        "specific skills to enable matching."
                    )
                    st.stop()

                summary = generate_resume_summary(
                    score, skills, missing
                )

            except ValueError as error:
                st.error(str(error))
                st.stop()

            except PyPDF2.errors.PdfReadError:
                st.error(
                    "We couldn't read this PDF. "
                    "Please upload a valid PDF file."
                )
                st.stop()

            except Exception:
                st.error(
                    "Something went wrong while analysing your resume. "
                    "Please try again."
                )
                st.stop()


        # RESULTS HEADER
        st.divider()

        st.markdown("""
        <div class="eyebrow">02 / YOUR RESULTS</div>
        <div class="result-heading">Your resume analysis</div>
        """, unsafe_allow_html=True)


        # MATCH SCORE
        score_col, verdict_col = st.columns([1, 1])

        with score_col:
            st.markdown("##### Resume–job match")
            st.markdown(
                f'<div class="score-number">{score:.2f}%</div>',
                unsafe_allow_html=True
            )
            st.progress(score / 100)

        with verdict_col:
            st.markdown("##### Overall verdict")

            if score >= 70:
                st.success(
                    "Strong match — your resume aligns well with this role."
                )
            elif score >= 40:
                st.warning(
                    "Moderate match — there are opportunities to improve."
                )
            else:
                st.error(
                    "Low match — consider tailoring your resume."
                )


        st.divider()


        # SKILL ANALYSIS
        st.markdown("### Skills breakdown")

        found_col, missing_col = st.columns(2)

        with found_col:
            st.markdown("##### ✓ Skills identified")

            if skills:
                for skill in skills:
                    st.markdown(
                        f'<span class="skill-found">✓ {skill}</span>',
                        unsafe_allow_html=True
                    )
            else:
                st.info("No matching skills found.")

        with missing_col:
            st.markdown("##### + Skills to strengthen")

            if missing:
                for skill in missing:
                    st.markdown(
                        f'<span class="skill-missing">{skill}</span>',
                        unsafe_allow_html=True
                    )
            else:
                st.success("All recognised skills matched!")


        st.divider()


        # ATS COMPATIBILITY
        st.markdown("### ATS compatibility")

        word_count = len(resume_text.split())

        check_col1, check_col2, check_col3 = st.columns(3)

        with check_col1:
            st.metric("Resume words", word_count)

            if word_count < 250:
                st.warning("Resume may be too short.")
            elif word_count > 900:
                st.warning("Resume may be too long.")
            else:
                st.success("Length is ATS-friendly.")

        with check_col2:
            st.metric(
                "Matched skills",
                f"{len(skills)} / {len(required)}"
            )

            if score < 40:
                st.warning("Low keyword alignment.")
            else:
                st.success("Keywords reasonably aligned.")

        with check_col3:
            st.metric("PDF readability", "Readable")
            st.success("Text-based PDF detected.")


        st.divider()


        # RESUME SUMMARY
        st.markdown("### Your resume summary")

        st.write(summary)
