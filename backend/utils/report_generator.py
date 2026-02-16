from io import BytesIO
from datetime import datetime

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER


def generate_pdf_report(result_data: dict) -> bytes:
    """
    Generate a professional ATS analysis PDF report using reportlab Platypus.
    Returns PDF as bytes.
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=(8.5 * inch, 11 * inch),
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
    )

    styles = getSampleStyleSheet()
    elements = []

    # ── Custom styles ──
    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        leading=28,
        alignment=TA_CENTER,
        spaceAfter=6,
        textColor=colors.HexColor("#1e1b4b"),
    )
    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=10,
        alignment=TA_CENTER,
        textColor=colors.grey,
        spaceAfter=20,
    )
    heading_style = ParagraphStyle(
        "SectionHead",
        parent=styles["Heading2"],
        fontSize=13,
        leading=18,
        textColor=colors.HexColor("#312e81"),
        spaceBefore=18,
        spaceAfter=8,
    )
    body_style = styles["Normal"]

    # ── Header ──
    elements.append(Paragraph("ATS Resume Analysis Report", title_style))
    elements.append(Paragraph(
        f"Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
        subtitle_style,
    ))

    # Horizontal rule
    hr_table = Table([[""]],  colWidths=[7 * inch])
    hr_table.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, -1), 1, colors.HexColor("#c7d2fe")),
    ]))
    elements.append(hr_table)
    elements.append(Spacer(1, 12))

    # ── Extract data ──
    scores = result_data.get("scores", {})
    details = result_data.get("details", {})
    section_scores = details.get("sections", {})
    final_score = result_data.get("final_score", 0)
    ai_prob = details.get("ai_probability", 0)

    # ── Final Score ──
    elements.append(Paragraph("Overall Result", heading_style))
    final_data = [
        ["Final ATS Score", f"{round(final_score, 1)}%"],
    ]
    final_table = Table(final_data, colWidths=[4 * inch, 3 * inch])
    final_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eef2ff")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#1e1b4b")),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 13),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#a5b4fc")),
    ]))
    elements.append(final_table)
    elements.append(Spacer(1, 10))

    # ── Score Breakdown ──
    elements.append(Paragraph("Score Breakdown", heading_style))
    score_header = ["Metric", "Score"]
    score_rows = [
        score_header,
        ["Keyword Match", f"{round(scores.get('keyword', 0), 1)}%"],
        ["Semantic Match", f"{round(scores.get('semantic', 0), 1)}%"],
        ["Skill Match", f"{round(scores.get('skill', 0), 1)}%"],
        ["Experience Match", f"{round(scores.get('experience', 0), 1)}%"],
        ["AI Probability", f"{round(ai_prob, 1)}%"],
    ]
    score_table = Table(score_rows, colWidths=[4 * inch, 3 * inch])
    score_table.setStyle(_table_style())
    elements.append(score_table)
    elements.append(Spacer(1, 10))

    # ── Section Scores ──
    if section_scores:
        elements.append(Paragraph("Section Scores", heading_style))
        sec_header = ["Section", "Score"]
        sec_rows = [sec_header]
        for key, value in section_scores.items():
            if key.lower() != "overall":
                sec_rows.append([key.capitalize(), f"{round(value, 1)}%"])
        if "overall" in section_scores:
            sec_rows.append(["Overall", f"{round(section_scores['overall'], 1)}%"])

        sec_table = Table(sec_rows, colWidths=[4 * inch, 3 * inch])
        sec_table.setStyle(_table_style())
        elements.append(sec_table)
        elements.append(Spacer(1, 10))

    # ── Skills ──
    skill_details = details.get("skills", {})
    missing = skill_details.get("missing_skills", [])
    matching = skill_details.get("matching_skills", [])

    if matching or missing:
        elements.append(Paragraph("Skill Analysis", heading_style))
        if matching:
            elements.append(Paragraph(
                f"<b>Matching Skills:</b> {', '.join(matching)}", body_style
            ))
            elements.append(Spacer(1, 4))
        if missing:
            elements.append(Paragraph(
                f"<b>Missing Skills:</b> {', '.join(missing)}", body_style
            ))
        elements.append(Spacer(1, 10))

    # ── Role Fit ──
    role_fit = details.get("role_fit", {})
    if role_fit.get("role"):
        elements.append(Paragraph("Role Classification", heading_style))
        elements.append(Paragraph(
            f"Predicted Role: <b>{role_fit['role']}</b> "
            f"(Confidence: {round(role_fit.get('confidence', 0) * 100, 1)}%)",
            body_style,
        ))
        elements.append(Spacer(1, 10))

    # ── Footer ──
    elements.append(Spacer(1, 20))
    footer_style = ParagraphStyle(
        "Footer", parent=styles["Normal"],
        fontSize=8, textColor=colors.grey, alignment=TA_CENTER,
    )
    elements.append(Paragraph(
        "Generated by AI ATS Resume Analyzer — Powered by NLP & Machine Learning",
        footer_style,
    ))

    doc.build(elements)
    return buffer.getvalue()


def _table_style():
    """Shared table style for score tables."""
    return TableStyle([
        # Header row
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#312e81")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 11),
        # Data rows
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 10),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f3ff")]),
        # Alignment
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        # Padding
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        # Borders
        ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#c7d2fe")),
        ("LINEBELOW", (0, 0), (-1, 0), 1, colors.HexColor("#4338ca")),
        ("LINEBELOW", (0, 1), (-1, -2), 0.4, colors.HexColor("#e0e7ff")),
    ])
