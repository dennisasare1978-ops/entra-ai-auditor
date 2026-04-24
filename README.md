# 🔐 Entra AI Security Auditor

## 📌 Overview

This project is an **AI-powered Microsoft Entra ID (Azure AD) security auditing tool** that connects to a live tenant using Microsoft Graph API, analyzes identity risks, and generates automated security reports.

The system combines:

* Microsoft Graph API (data collection)
* Azure OpenAI (AI analysis)
* Python (automation + logic)

---

## 🚀 Key Features

* 🔍 **Global Administrator Discovery**
* 🔐 **MFA Status Detection**
* ⚠️ **Risk Classification (LOW / CRITICAL)**
* 📊 **Risk Percentage Calculation**
* 🤖 **AI-Powered Security Analysis**
* 📄 **Automated PDF Audit Report**

---

## 🧠 Architecture

1. Authenticate to Microsoft Entra ID using App Registration
2. Retrieve identity & role data via Microsoft Graph API
3. Analyze:

   * Privileged accounts
   * MFA configuration
4. Send structured data to Azure OpenAI
5. Generate:

   * Security insights
   * Risk summary
   * Remediation steps

---

## 🛠️ Tech Stack

* Python
* Microsoft Graph API
* Azure OpenAI (GPT-4o)
* ReportLab (PDF generation)

---

## 🔑 Permissions Used

* `User.Read.All`
* `Directory.Read.All`
* `RoleManagement.Read.Directory`
* `UserAuthenticationMethod.Read.All`
* `AuditLog.Read.All`

---

## 📊 Sample Output

* 8 Global Administrators detected
* 7 without MFA (**87.5% exposure**)
* Overall Risk: **CRITICAL**

---

## 🚨 Key Finding

> Majority of Global Admin accounts lacked MFA, creating a high likelihood of tenant compromise.

---

## 🧪 How to Run

```bash
git clone https://github.com/yourusername/entra-ai-auditor.git
cd entra-ai-auditor
pip install -r requirements.txt
python3 app.py
```

---

## ⚙️ Environment Variables

Create `.env` file:

```
CLIENT_ID=...
CLIENT_SECRET=...
TENANT_ID=...

AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_KEY=...
DEPLOYMENT_NAME=gpt-4o
```

---

## 📄 Output

* Console-based AI assistant
* PDF report: `entra_audit_report.pdf`

---

## 🎯 Use Case

Designed for:

* Identity & Access Management (IAM)
* Cloud Security Analysis
* FinTech / Compliance environments

---

## 📌 Future Improvements

* Conditional Access Policy analysis
* Sign-in risk detection
* Service principal auditing
* Web dashboard (Flask)

---

## 👤 Author

Kwabena
Cybersecurity | Cloud | Identity & Access Management

