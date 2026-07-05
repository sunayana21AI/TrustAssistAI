from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime


def generate_report(
        extracted_text,
        status,
        threat_level,
        category,
        score,
        features,
        recommendation
):

    filename = "Security_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>TrustAssist AI Pro</b>", styles["Title"]))

    story.append(
        Paragraph(
            f"Generated on: {datetime.now()}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Threat Status:</b> {status}", styles["Heading2"])
    )

    story.append(
        Paragraph(f"<b>Threat Level:</b> {threat_level}", styles["Heading2"])
    )

    story.append(
        Paragraph(f"<b>Threat Category:</b> {category}", styles["Heading2"])
    )

    story.append(
        Paragraph(f"<b>Risk Score:</b> {score}%", styles["Heading2"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Extracted Message</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(extracted_text, styles["BodyText"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Detected Indicators</b>", styles["Heading2"])
    )

    for f in features:

        story.append(
            Paragraph(f"- {f}", styles["BodyText"])
        )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Recommendation</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(recommendation, styles["BodyText"])
    )

    doc.build(story)

    return filename