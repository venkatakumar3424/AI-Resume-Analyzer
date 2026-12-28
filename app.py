
import streamlit as st

from modules.resume_parser import extract_resume_text
from modules.skill_extractor import (
    extract_skills,
    match_job_skills
)
from modules.resume_scorer import calculate_resume_score
from modules.career_recommender import recommend_careers
from modules.pdf_report import create_pdf_report


# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    font-size: 38px;
    font-weight: bold;
    color: #243b64;
}
.subtitle {
    color: #64748b;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<p class="title">🚀 AI Resume Analyzer 2.0</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Analyze your resume and discover career opportunities.</p>',
    unsafe_allow_html=True
)

st.divider()


# Candidate Information
st.subheader("👤 Candidate Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Enter your name")

with col2:
    resume = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "docx"]
    )

job_description = st.text_area(
    "📋 Paste Job Description",
    height=150
)


# Analyze Button
if st.button("🔍 Analyze My Resume", use_container_width=True):

    if not name or not resume:

        st.warning("Please enter your name and upload your resume.")

    else:

        try:

            # 1. Resume Parsing
            resume_text = extract_resume_text(resume)

            if not resume_text.strip():
                st.error("Could not extract text from this resume.")
                st.stop()

            st.success("Resume analyzed successfully!")

            st.divider()

            # 2. Skill Extraction
            found_skills = extract_skills(resume_text)

            st.subheader("🛠️ Skills Found")

            if found_skills:
                st.write(" | ".join(found_skills))
            else:
                st.warning("No matching skills found.")

            # 3. Job Description Matching
            st.subheader("🎯 Job Description Matching")

            matched_skills = []
            missing_skills = []
            match_percentage = None

            if job_description.strip():

                (
                    matched_skills,
                    missing_skills,
                    match_percentage
                ) = match_job_skills(
                    found_skills,
                    job_description
                )

                st.metric(
                    "Job Match",
                    f"{match_percentage:.1f}%"
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.success("Matched Skills")
                    st.write(matched_skills or ["None"])

                with col2:
                    st.warning("Missing Skills")
                    st.write(missing_skills or ["None"])

            else:
                st.info("Enter a job description to check job matching.")

            # 4. Resume Scoring
            st.divider()
            st.subheader("📊 Resume Score")

            score, score_details = calculate_resume_score(
                resume_text,
                found_skills
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Resume Score", f"{score}/100")
                st.progress(score / 100)

            with col2:
                st.metric("Skills Identified", len(found_skills))

            for category, points in score_details.items():
                st.write(f"**{category}:** {points}")

            # 5. Career Recommendations
            st.divider()
            st.subheader("💼 Career Recommendations")

            recommendations = recommend_careers(found_skills)

            for item in recommendations[:5]:

                with st.expander(
                    f"{item['career']} - {item['match']}% Match"
                ):

                    st.write(
                        "**Matched Skills:**",
                        item["matched_skills"] or ["None"]
                    )

                    st.write(
                        "**Skills to Learn:**",
                        item["missing_skills"] or ["None"]
                    )

                    st.progress(item["match"] / 100)

            # 6. Resume Improvement Suggestions
            st.divider()
            st.subheader("💡 Resume Improvement Suggestions")

            if missing_skills:

                for skill in missing_skills:
                    st.write(f"📌 Consider learning {skill}.")

            else:
                st.info(
                    "No missing job skills identified, "
                    "or no job description was provided."
                )

            if not any(
                word in resume_text.lower()
                for word in ["internship", "experience", "work history"]
            ):
                st.write(
                    "📌 Consider adding relevant internships "
                    "or practical experience, if applicable."
                )

            if "project" not in resume_text.lower():
                st.write(
                    "📌 Consider adding relevant academic "
                    "or personal projects."
                )

            # 7. PDF Report Generation
            st.divider()
            st.subheader("📄 Download Analysis Report")

            report_file = create_pdf_report(
                name,
                found_skills,
                match_percentage,
                matched_skills,
                missing_skills,
                score,
                score_details,
                recommendations
            )

            with open(report_file, "rb") as file:

                st.download_button(
                    label="📥 Download Analysis Report (PDF)",
                    data=file.read(),
                    file_name="Resume_Analysis_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            # 8. Extracted Resume Text
            with st.expander("📄 View Extracted Resume Text"):
                st.write(resume_text)

            st.success("🎉 All analysis features completed!")

        except Exception as e:

            st.error(f"Something went wrong: {e}")
