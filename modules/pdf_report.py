
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def create_pdf_report(
    name,
    found_skills,
    match_percentage,
    matched_skills,
    missing_skills,
    score,
    score_details,
    recommendations
):

    file_path = "Resume_Analysis_Report.pdf"

    pdf = canvas.Canvas(file_path, pagesize=A4)

    width, height = A4
    y = height - 50

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, y, "AI Resume Analyzer Report")

    y -= 40

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, f"Candidate: {name}")

    y -= 35

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Skills Found")

    y -= 25

    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        50, y,
        ", ".join(found_skills) or "None"
    )

    y -= 40

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Job Description Match")

    y -= 25

    pdf.setFont("Helvetica", 10)

    match_text = (
        f"{match_percentage:.1f}%"
        if match_percentage is not None
        else "Not provided"
    )

    pdf.drawString(50, y, f"Match: {match_text}")

    y -= 25
    pdf.drawString(
        50, y,
        "Matched: " + (", ".join(matched_skills) or "None")
    )

    y -= 25
    pdf.drawString(
        50, y,
        "Missing: " + (", ".join(missing_skills) or "None")
    )

    y -= 40

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Resume Score")

    y -= 25

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, y, f"Total Score: {score}/100")

    y -= 30

    for category, points in score_details.items():

        pdf.drawString(
            50, y,
            f"{category}: {points}"
        )

        y -= 20

    y -= 20

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Career Recommendations")

    y -= 25

    pdf.setFont("Helvetica", 10)

    for item in recommendations[:5]:

        pdf.drawString(
            50, y,
            f"{item['career']}: {item['match']}%"
        )

        y -= 20

        if y < 70:
            pdf.showPage()
            y = height - 50
            pdf.setFont("Helvetica", 10)

    pdf.save()

    return file_path
