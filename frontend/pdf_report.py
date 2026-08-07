from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf_report(
    filename,
    question,
    answer,
    confidence,
    evidence,
    verification,
    citations
):

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    story = []

    story.append(
        Paragraph(
            "ResearchMindAI v5.0 Report",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 12))

    story.append(
        Paragraph(
            f"<b>Research Question:</b><br/>{question}",
            styles["BodyText"]
        )
    )

    story.append(Spacer(1, 12))

    story.append(
        Paragraph(
            f"""
<b>Confidence Score:</b> {confidence}%<br/>
<b>Evidence Strength:</b> {evidence}<br/>
<b>Verification Score:</b> {verification}%
""",
            styles["BodyText"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "AI Research Report",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            answer.replace("\n", "<br/>"),
            styles["BodyText"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Research Citations",
            styles["Heading2"]
        )
    )

    for citation in citations:
        story.append(
            Paragraph(
                f"""
Source: {citation.get('source')}<br/>
Page: {citation.get('page')}<br/>
Excerpt:<br/>
{citation.get('excerpt')}
""",
                styles["BodyText"]
            )
        )

        story.append(Spacer(1, 12))

    doc.build(story)

    return filename