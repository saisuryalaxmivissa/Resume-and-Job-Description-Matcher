import PyPDF2

# Skill database
SKILLS_DB = [
    "python", "java", "c++", "html", "css", "javascript",
    "sql", "machine learning", "data analysis",
    "communication", "teamwork"
]


def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text.lower()


def analyze_resume(text):
    found_skills = []
    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)

    score = int((len(found_skills) / len(SKILLS_DB)) * 100)
    missing_skills = [s for s in SKILLS_DB if s not in found_skills]

    return found_skills, score, missing_skills


def give_feedback(score):
    if score >= 80:
        return " Excellent Resume! You're job-ready!"
    elif score >= 50:
        return " Good Resume, but can be improved."
    else:
        return " Resume needs improvement. Add more skills."


# MAIN PROGRAM
print("\n" + "=" * 50)
print("Resume and Job Description Matcher")
print("=" * 50)

file_path = input("\nEnter resume PDF filename: ")

text = extract_text_from_pdf(file_path)

skills, score, missing = analyze_resume(text)

print("\n ANALYSIS RESULT")
print("-" * 50)

print(f" Skills Found ({len(skills)}):")
for s in skills:
    print("   •", s.title())

print("\n Missing Skills:")
for m in missing:
    print("   •", m.title())

print("\n Resume Score:", score, "/ 100")
print(" Feedback:", give_feedback(score))

print("\n" + "=" * 50)
print(" Analysis Complete")
print("=" * 50)
