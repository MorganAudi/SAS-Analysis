from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.pdfgen import canvas
import os

# Create PDF
doc = SimpleDocTemplate("KESRETI_Weed_Control_Report.pdf", pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
styles = getSampleStyleSheet()

# Custom styles
title_style = ParagraphStyle('TitleStyle', parent=styles['Title'], fontSize=16, spaceAfter=30)
heading_style = ParagraphStyle('HeadingStyle', parent=styles['Heading1'], fontSize=14, spaceAfter=12)
subheading_style = ParagraphStyle('SubHeadingStyle', parent=styles['Heading2'], fontSize=12, spaceAfter=10)
normal_style = styles['Normal']

story = []

# Header / Title
story.append(Paragraph("KENYA SUGAR RESEARCH AND TRAINING INSTITUTE (KESRETI)", title_style))
story.append(Paragraph("HEADQUARTERS", styles['Title']))
story.append(Spacer(1, 12))

story.append(Paragraph("STATISTICAL ANALYSIS REPORT", title_style))
story.append(Paragraph("Weed Control Treatments in Sugarcane: Negative Binomial GLM Analysis", heading_style))
story.append(Spacer(1, 24))

# Metadata
story.append(Paragraph("<b>Prepared by:</b> [Your Name], Industrial Attachment Student", normal_style))
story.append(Paragraph("<b>Supervisor:</b> Dr. Victor Otieno, Statistician", normal_style))
story.append(Paragraph("<b>Date:</b> June 24, 2026", normal_style))
story.append(Spacer(1, 24))

# 1. Introduction
story.append(Paragraph("1. INTRODUCTION", heading_style))
intro_text = """
This report summarizes the statistical analysis of weed count data from a sugarcane field experiment conducted to evaluate the efficacy of various weed control treatments. 
The analysis utilized SAS PROC GENMOD and PROC GLIMMIX with a Negative Binomial distribution to appropriately model overdispersed count data.
"""
story.append(Paragraph(intro_text, normal_style))
story.append(Spacer(1, 12))

# 2. Methodology
story.append(Paragraph("2. METHODOLOGY", heading_style))

story.append(Paragraph("2.1 Data Description", subheading_style))
data_text = """
• Dataset: WORK.IMPORT (96 observations, 19 variables)<br/>
• Dependent Variable: AllWeeds (total weed count)<br/>
• Factors: TRT (6 levels: DKTOLE_150, DKTOLE_200, DKTOLE_250, MERLIN_200, ROUGING, UNTREATED), Week (2,4,6,8), REP (1-4)
"""
story.append(Paragraph(data_text, normal_style))
story.append(Spacer(1, 12))

story.append(Paragraph("2.2 Statistical Model", subheading_style))
model_text = """
A Generalized Linear Model with Negative Binomial distribution and Log link was fitted:<br/>
AllWeeds ~ TRT + Week + TRT×Week + REP<br/>
Dispersion parameter ≈ 0.6105 (estimated by maximum likelihood).
"""
story.append(Paragraph(model_text, normal_style))
story.append(Spacer(1, 12))

# 3. Key Results
story.append(Paragraph("3. KEY RESULTS AND INTERPRETATION", heading_style))

story.append(Paragraph("3.1 Model Fit and Significance Tests", subheading_style))
fit_text = """
Type 3 Analysis (GENMOD):<br/>
• TRT: χ² = 142.05, p < 0.0001 (Highly Significant)<br/>
• Week: p = 1.0000 (Not Significant)<br/>
• TRT×Week: p = 0.9633 (Not Significant)<br/>
• REP: p = 0.0061 (Significant)
"""
story.append(Paragraph(fit_text, normal_style))
story.append(Spacer(1, 12))

# TRT Least Squares Means Table
story.append(Paragraph("TRT Least Squares Means (Log Scale)", subheading_style))
means_data = [
    ["TRT", "Estimate", "Std Error", "z Value", "Pr > |z|"],
    ["DKTOLE_150", "4.0573", "0.2102", "19.30", "<.0001"],
    ["DKTOLE_200", "4.0085", "0.2254", "17.79", "<.0001"],
    ["DKTOLE_250", "2.7375", "0.2097", "13.05", "<.0001"],
    ["MERLIN_200", "2.7318", "0.2214", "12.34", "<.0001"],
    ["ROUGING", "-20.2264", "5965.22", "-0.00", "0.9973"],
    ["UNTREATED", "4.8374", "0.2053", "23.56", "<.0001"]
]
means_table = Table(means_data, colWidths=[1.5*inch, 1*inch, 1*inch, 1*inch, 1*inch])
means_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
    ('GRID', (0,0), (-1,-1), 0.5, colors.black),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
]))
story.append(means_table)
story.append(Spacer(1, 18))

story.append(Paragraph("Key Interpretation: DKTOLE_250 and MERLIN_200 showed the strongest weed suppression.", normal_style))
story.append(Spacer(1, 12))

# 4. Conclusion and Recommendations
story.append(Paragraph("4. CONCLUSION", heading_style))
concl_text = """
The analysis demonstrates that DKTOLE at 250 g/ha and MERLIN_200 are highly effective in reducing weed populations compared to the untreated control. Treatment effects were consistent across weeks.
"""
story.append(Paragraph(concl_text, normal_style))
story.append(Spacer(1, 12))

story.append(Paragraph("5. RECOMMENDATIONS", heading_style))
rec_text = """
1. Recommend DKTOLE_250 and MERLIN_200 for further field validation and possible inclusion in KESRETI weed management guidelines.<br/>
2. Investigate mechanical rouging further with refined experimental protocols.<br/>
3. Continue using Negative Binomial models for future count data analyses.
"""
story.append(Paragraph(rec_text, normal_style))
story.append(Spacer(1, 24))

story.append(Paragraph("Prepared for review by Dr. Victor Otieno.", normal_style))
story.append(Spacer(1, 36))
story.append(Paragraph("End of Report", styles['Title']))

# Build PDF
doc.build(story)

print("PDF report generated successfully: KESRETI_Weed_Control_Report.pdf")