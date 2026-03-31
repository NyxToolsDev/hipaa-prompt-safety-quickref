"""Generate printable PDF for HIPAA Prompt Safety Quick Reference Card."""

import os
import importlib.util

# Parent module has a hyphen in filename, so use importlib
parent_dir = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
spec = importlib.util.spec_from_file_location("generate_pdfs", os.path.join(parent_dir, "generate-pdfs.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
ChecklistPDF = mod.ChecklistPDF


def generate_hipaa_quickref():
    pdf = ChecklistPDF("P", "mm", "A4")
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_margins(15, 15, 15)
    pdf.add_page()

    pdf.add_title(
        "HIPAA Prompt Safety",
        "Quick Reference Card"
    )
    pdf.ln(1)
    pdf.add_callout(
        "Print this page. Post it near every workstation where AI tools are used."
    )
    pdf.ln(2)

    # Decision tree
    pdf.add_section("Before Every AI Prompt, Ask These 5 Questions")
    questions = [
        ("Q1", "Is this tool on the APPROVED TOOLS list?", "If NO --> STOP. Do not use this tool for work."),
        ("Q2", "Does my task involve patient data, PHI, or data from the EHR?", "If NO --> Proceed with approved tool. Verify outputs."),
        ("Q3", "Is the tool covered by a BAA for this use case?", "If NO --> STOP. Contact AI Governance Committee."),
        ("Q4", "Can I accomplish this task WITHOUT including PHI?", "If YES --> Remove all PHI. Use de-identified or synthetic data."),
        ("Q5", "Is including PHI strictly necessary for this approved use case?", "If YES --> Use MINIMUM NECESSARY PHI only."),
    ]
    for q_num, question, action in questions:
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(*pdf.ACCENT)
        pdf.cell(12, 6, q_num)
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*pdf.DARK)
        pdf.cell(100, 6, question)
        pdf.set_font("Helvetica", "", 8)
        pdf.set_text_color(*pdf.MUTED)
        pdf.cell(0, 6, action)
        pdf.ln(7)

    pdf.ln(2)
    pdf.add_callout("When in doubt at any step: Do not proceed. Ask your Privacy Officer.")
    pdf.ln(2)

    # 18 identifiers
    pdf.add_section("The 18 HIPAA Identifiers -- Never in Non-Approved AI Tools")

    # Table header
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(*pdf.ACCENT)
    pdf.cell(8, 6, "#", border="B", align="C")
    pdf.cell(55, 6, "Identifier", border="B")
    pdf.cell(0, 6, "Common Prompt Mistake", border="B")
    pdf.ln(7)

    identifiers = [
        ("1", "Names", '"Write a discharge summary for John Smith"'),
        ("2", "Geographic data (< state)", "Including city, street, ZIP code"),
        ("3", "Dates (except year)", "Birth dates, admission/discharge dates"),
        ("4", "Phone numbers", '"Call the patient at 555-0123"'),
        ("5", "Fax numbers", "Including in referral requests"),
        ("6", "Email addresses", '"Email results to patient@email.com"'),
        ("7", "Social Security Numbers", "Any context whatsoever"),
        ("8", "Medical record numbers", '"Look up MRN 12345678"'),
        ("9", "Health plan beneficiary #s", "Insurance member IDs"),
        ("10", "Account numbers", "Billing or financial accounts"),
        ("11", "Certificate/license #s", "DEA numbers, license numbers"),
        ("12", "Vehicle identifiers", "License plate numbers"),
        ("13", "Device identifiers", "Serial numbers of implants/devices"),
        ("14", "Web URLs", "Patient portal links"),
        ("15", "IP addresses", "System logs with IP addresses"),
        ("16", "Biometric identifiers", "Fingerprints, voiceprints"),
        ("17", "Full-face photographs", "Photos or comparable images"),
        ("18", "Any unique identifier", "Any code that could identify a patient"),
    ]

    pdf.set_font("Helvetica", "", 7.5)
    pdf.set_text_color(*pdf.DARK)
    for num, name, mistake in identifiers:
        if pdf.get_y() > 265:
            pdf.add_page()
        pdf.cell(8, 4.5, num, align="C")
        pdf.set_font("Helvetica", "B", 7.5)
        pdf.cell(55, 4.5, name)
        pdf.set_font("Helvetica", "", 7.5)
        pdf.cell(0, 4.5, mistake)
        pdf.ln(4.5)

    # Page 2: Safe vs Unsafe + checklists
    pdf.add_page()

    pdf.add_section("Safe vs. Unsafe Prompts")

    pdf.set_fill_color(255, 235, 235)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(180, 30, 30)
    pdf.cell(0, 6, "UNSAFE -- Never do this with non-approved tools:", fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Courier", "", 8)
    pdf.set_text_color(*pdf.DARK)
    unsafe = (
        'Summarize this patient encounter: John Smith, DOB 03/15/1952,\n'
        'MRN 12345678, was seen today for follow-up of his Type 2 diabetes.\n'
        'His A1C is 8.2%. He lives at 456 Elm St, Springfield, IL 62701.'
    )
    pdf.multi_cell(0, 4, unsafe)
    pdf.ln(3)

    pdf.set_fill_color(235, 255, 235)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(30, 130, 30)
    pdf.cell(0, 6, "SAFE -- General guidance with any approved tool:", fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Courier", "", 8)
    pdf.set_text_color(*pdf.DARK)
    safe = (
        'Write a template for a follow-up visit note for a patient with\n'
        'uncontrolled Type 2 diabetes. Include sections for subjective\n'
        'complaints, objective findings including A1C, assessment, and plan.\n'
        'Do not include any real patient information.'
    )
    pdf.multi_cell(0, 4, safe)
    pdf.ln(3)

    # The pattern table
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(*pdf.ACCENT)
    pdf.cell(90, 6, "Unsafe Pattern", border="B")
    pdf.cell(0, 6, "Safe Alternative", border="B")
    pdf.ln(7)

    patterns = [
        ("Real patient names", 'No names or "Patient A"'),
        ("Specific dates of birth", 'Age ranges ("65-70 year old")'),
        ("MRN, SSN, insurance IDs", "No identifiers"),
        ("Specific addresses", "No location data"),
        ("Copy-paste from EHR", "Describe the scenario generically"),
        ('"My patient who..."', '"A patient with..."'),
    ]
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(*pdf.DARK)
    for unsafe_p, safe_p in patterns:
        pdf.set_font("Helvetica", "", 8)
        pdf.cell(90, 5, unsafe_p)
        pdf.set_font("Helvetica", "B", 8)
        pdf.cell(0, 5, safe_p)
        pdf.ln(5)

    pdf.ln(4)

    # ALWAYS / NEVER columns
    pdf.add_section("Always / Never")

    col_w = (pdf.w - pdf.l_margin - pdf.r_margin - 4) / 2
    x_left = pdf.l_margin
    x_right = pdf.l_margin + col_w + 4
    y_start = pdf.get_y()

    # ALWAYS column
    pdf.set_xy(x_left, y_start)
    pdf.set_fill_color(235, 255, 235)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(30, 130, 30)
    pdf.cell(col_w, 6, "ALWAYS", fill=True, align="C")
    pdf.ln(7)

    always_items = [
        "Verify AI outputs before using",
        "Use templates and synthetic data",
        "Complete required AI safety training",
        "Check the approved tools list (it changes quarterly)",
        "Review all AI-generated clinical docs before signing",
    ]
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(*pdf.DARK)
    for item in always_items:
        pdf.set_x(x_left)
        pdf.cell(4, 5, "-")  # bullet
        pdf.cell(col_w - 4, 5, item)
        pdf.ln(5)

    y_after_always = pdf.get_y()

    # NEVER column
    pdf.set_xy(x_right, y_start)
    pdf.set_fill_color(255, 235, 235)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(180, 30, 30)
    pdf.cell(col_w, 6, "NEVER", fill=True, align="C")

    never_items = [
        "Enter PHI into ChatGPT, Gemini, or consumer AI",
        "Upload documents with PHI to non-approved platforms",
        "Use AI clinical content without clinician review",
        "Share AI tool credentials with others",
        "Assume a tool is approved -- verify first",
    ]
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(*pdf.DARK)
    y_pos = y_start + 7
    for item in never_items:
        pdf.set_xy(x_right, y_pos)
        pdf.cell(4, 5, "-")
        pdf.cell(col_w - 4, 5, item)
        y_pos += 5

    pdf.set_y(max(y_after_always, y_pos) + 4)

    # Report section
    pdf.add_section("Report Immediately If:")
    report_items = [
        "You or someone entered PHI into a non-approved AI tool",
        "You received AI output containing unexpected patient information",
        "You identified a clinical safety concern with AI-generated content",
        "You discovered unauthorized AI tool use in your department",
    ]
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(*pdf.DARK)
    for item in report_items:
        pdf.cell(4, 6, "-")
        pdf.cell(0, 6, item)
        pdf.ln(6)

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*pdf.ACCENT)
    pdf.cell(0, 6, "How to Report:", new_x="LMARGIN", new_y="NEXT")
    pdf.add_field_line("Privacy Officer:")
    pdf.add_field_line("Incident System:")
    pdf.add_field_line("Anonymous Hotline:")

    pdf.ln(2)
    pdf.add_callout(
        "Do not attempt to investigate or fix the issue yourself. "
        "Preserve evidence (screenshots, prompts, outputs). Report immediately. "
        "There is no penalty for good-faith reporting."
    )

    # Footer CTA
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(*pdf.MUTED)
    pdf.multi_cell(0, 4,
        "This quick reference card is extracted from the HIPAA Prompt Safety Guidelines "
        "in the Healthcare AI Governance Kit. The full kit includes 11 templates covering "
        "policy, training, vendor evaluation, incident response, Colorado AI Act compliance, "
        "maturity assessment, and governance org charts.\n\n"
        "Learn more: nyxtools.gumroad.com"
    )

    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 7)
    pdf.cell(0, 4, "Copyright 2026 NyxTools. Free to use and distribute with attribution.", align="C")

    out = "C:/ClaudeProjects/products/free-repos/hipaa-prompt-safety-quickref/HIPAA-Prompt-Safety-Quick-Reference.pdf"
    pdf.output(out)
    print(f"Generated: {out}")


if __name__ == "__main__":
    generate_hipaa_quickref()
