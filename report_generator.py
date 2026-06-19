from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_report(
    content,
    filename
):

    pdf = SimpleDocTemplate(
        filename
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Image(
            "assets/logo.png",
            width=80,
            height=80
        )
    )

    elements.append(
        Spacer(
            1,
            10
        )
    )

    elements.append(
        Paragraph(
            "AI Career Assistant Report",
            styles["Heading1"]
        )
    )

    elements.append(
        Spacer(
            1,
            20
        )
    )

    elements.append(
        Paragraph(
            content,
            styles["BodyText"]
        )
    )

    pdf.build(
        elements
    )