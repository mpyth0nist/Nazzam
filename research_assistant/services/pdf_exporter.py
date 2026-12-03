import markdown

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)
from xml.sax.saxutils import escape


def export_pdf(article: str, filename: str = "research_article.pdf"):
    html = markdown.markdown(article)

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    story = []

    # Basic Markdown-to-ReportLab paragraph conversion
    import re

    for block in re.split(r"\n+", html):
        block = block.strip()

        if not block:
            continue

        heading_match = re.match(r"<h([1-6])>(.*?)</h\1>", block)

        if heading_match:
            level = int(heading_match.group(1))
            text = escape(heading_match.group(2))

            story.append(
                Paragraph(text, styles[f"Heading{min(level, 3)}"])
            )
        else:
            text = re.sub(r"<p>|</p>", "", block)
            story.append(Paragraph(text, styles["BodyText"]))

        story.append(Spacer(1, 8))

    doc.build(story)