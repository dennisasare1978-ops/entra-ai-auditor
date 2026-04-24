from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def generate_pdf(admins, summary, ai_text):
    doc = SimpleDocTemplate("entra_audit_report.pdf")
    styles = getSampleStyleSheet()

    elements = []

    # =========================
    # TITLE
    # =========================
    elements.append(Paragraph("Microsoft Entra ID Security Audit Report", styles["Title"]))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph(f"Generated Automatically by Entra AI Auditor", styles["Normal"]))
    elements.append(Paragraph(f"Report Timestamp: {datetime.utcnow()} UTC", styles["Normal"]))
    elements.append(Spacer(1, 20))

    # =========================
    # EXECUTIVE SUMMARY
    # =========================
    elements.append(Paragraph("1. Executive Summary", styles["Heading2"]))

    exec_text = f"""
    This report was automatically generated using real-time data retrieved from Microsoft Entra ID via Microsoft Graph API.
    The system identified {summary['total_admins']} Global Administrator accounts, of which {summary['critical_admins']} are classified as CRITICAL due to missing Multi-Factor Authentication (MFA).
    This represents an exposure level of {summary['critical_percentage']}%, indicating a high likelihood of tenant compromise if left unresolved.
    """
    elements.append(Paragraph(exec_text, styles["Normal"]))
    elements.append(Spacer(1, 15))

    # =========================
    # DATA EVIDENCE (VERY IMPORTANT)
    # =========================
    elements.append(Paragraph("2. Data Evidence (System Generated)", styles["Heading2"]))

    elements.append(Paragraph(
        "The following data was collected directly from Microsoft Graph API and analyzed programmatically:",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 10))

    for a in admins:
        text = f"""
        Name: {a['name']}<br/>
        UPN: {a['upn']}<br/>
        MFA Status: {a['mfa']}<br/>
        Risk Level: {a['risk']}<br/>
        """
        elements.append(Paragraph(text, styles["Normal"]))
        elements.append(Spacer(1, 8))

    # =========================
    # RISK METRICS
    # =========================
    elements.append(Spacer(1, 15))
    elements.append(Paragraph("3. Risk Metrics", styles["Heading2"]))

    metrics = f"""
    Total Global Administrators: {summary['total_admins']}<br/>
    Administrators with MFA Enabled: {summary['secure_admins']}<br/>
    Administrators with MFA Disabled: {summary['critical_admins']}<br/>
    Exposure Percentage: {summary['critical_percentage']}%<br/>
    Overall Tenant Risk Level: {summary['overall_risk']}
    """
    elements.append(Paragraph(metrics, styles["Normal"]))
    elements.append(Spacer(1, 15))

    # =========================
    # TECHNICAL FINDINGS
    # =========================
    elements.append(Paragraph("4. Technical Findings", styles["Heading2"]))

    findings = """
    - A significant number of privileged accounts lack Multi-Factor Authentication (MFA).
    - Global Administrator role is assigned to multiple accounts, increasing attack surface.
    - Weak authentication controls expose the tenant to credential-based attacks.
    - Accounts without MFA are highly susceptible to phishing, brute-force, and password spraying attacks.
    """
    elements.append(Paragraph(findings, styles["Normal"]))
    elements.append(Spacer(1, 15))

    # =========================
    # AI ANALYSIS (CLEANED)
    # =========================
    elements.append(Paragraph("5. AI Security Analysis", styles["Heading2"]))

    clean_ai = ai_text.replace("**", "").replace("\n", "<br/>")
    elements.append(Paragraph(clean_ai, styles["Normal"]))
    elements.append(Spacer(1, 15))

    # =========================
    # IMPACT
    # =========================
    elements.append(Paragraph("6. Impact Assessment", styles["Heading2"]))

    impact = """
    If one or more privileged accounts are compromised, an attacker could gain full administrative control of the tenant.
    This includes the ability to modify users, assign roles, access sensitive data, and disable security controls.
    The likelihood of compromise is significantly increased due to the absence of MFA.
    """
    elements.append(Paragraph(impact, styles["Normal"]))
    elements.append(Spacer(1, 15))

    # =========================
    # RECOMMENDATIONS
    # =========================
    elements.append(Paragraph("7. Recommendations", styles["Heading2"]))

    recommendations = """
    1. Immediately enforce Multi-Factor Authentication (MFA) for all Global Administrators.
    2. Reduce the number of Global Administrator accounts following least privilege principles.
    3. Implement Conditional Access Policies to enforce strong authentication.
    4. Monitor sign-in activity and investigate suspicious behavior.
    5. Implement Privileged Identity Management (PIM) for just-in-time access control.
    """
    elements.append(Paragraph(recommendations, styles["Normal"]))

    # =========================
    # FOOTER PROOF
    # =========================
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(
        "This report was generated automatically by a Python-based AI security auditing system using live tenant data.",
        styles["Italic"]
    ))

    doc.build(elements)
    print("📄 Clean professional report generated: entra_audit_report.pdf")
