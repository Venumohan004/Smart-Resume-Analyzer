import streamlit as st
from resume_paper import extract_text
from skill_match import find_skills
from compare import compare

st.set_page_config(page_title="Smart Resume Analyzer")

st.title("📄 Smart Resume Analyzer")

uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"])

if uploaded_file is not None:

    st.success("Resume Uploaded Successfully!")

    # Extract resume text
    text = extract_text(uploaded_file)

    st.subheader("Resume Text")
    st.write(text)

    # Find skills
    found_skills = find_skills(text)

    st.subheader("Skills Found")
    for skill in found_skills:
        st.write("✅", skill)

    # Job Description
    st.subheader("Job Description")
    job_description = st.text_area("Paste Job Description")

    if job_description:

        # Compare skills
        matched = compare(found_skills, job_description)

        st.subheader("Matched Skills")
        for skill in matched:
            st.write("✅", skill)

        # ATS Score
        score = (len(matched) / len(found_skills)) * 100 if found_skills else 0

        st.subheader("ATS Score")
        st.write(f"{score:.2f}%")