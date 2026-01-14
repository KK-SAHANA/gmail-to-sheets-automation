# 📧 Gmail to Google Sheets Automation

A Python-based automation system that seamlessly connects **Gmail** and **Google Sheets** to log real-time email data in a structured and secure manner. This project demonstrates practical API integration, OAuth 2.0 authentication, and clean automation design using official Google APIs.

---

## 🚀 Project Overview

This application reads **unread emails** from a Gmail inbox and automatically appends essential email details into a Google Sheet. Each email is processed only once, ensuring **no duplicate entries** even if the script is run multiple times.

The project is designed with a strong focus on:
- Security (OAuth 2.0, no credential leakage)
- Reliability (idempotent execution)
- Maintainability (modular Python code)

---

## 🎯 Key Objectives

- Authenticate securely using **OAuth 2.0**
- Fetch only **unread inbox emails**
- Extract:
  - Sender
  - Subject
  - Date & time
  - Plain-text email content
- Append email data as **new rows** in Google Sheets
- Mark emails as **read** after successful processing
- Prevent duplicate entries on re-run
- Handle long email content safely within Google Sheets limits

---

## 🛠️ Technologies Used

- **Python 3**
- **Gmail API**
- **Google Sheets API**
- **OAuth 2.0 Authentication**
- Google API Python Client Libraries

---

## 📂 Project Structure

gmail-to-sheets/
│
├── src/
│ ├── gmail_service.py # Gmail authentication & email fetching
│ ├── email_parser.py # Email header & body parsing logic
│ ├── sheets_service.py # Google Sheets append operations
│ └── main.py # Application entry point
│
├── credentials/
│ └── credentials.json # OAuth credentials (NOT committed)
│
├── .gitignore # Prevents sensitive data leaks
├── requirements.txt # Project dependencies
├── config.py # Configuration & constants
├── README.md # Project documentation


---

## 🔐 Authentication Flow

The project uses **OAuth 2.0 (Installed App Flow)**:
1. User authorizes Gmail and Google Sheets access via browser
2. Access token is stored locally (`token.json`)
3. On subsequent runs, the token is reused or refreshed automatically
4. No service accounts or hardcoded credentials are used

---

## 🔄 Duplicate Prevention Strategy

Duplicate entries are avoided using **Gmail’s unread state**:
- Only emails labeled as **UNREAD** are processed
- After successful insertion into Google Sheets, emails are marked as **READ**
- On re-running the script, previously processed emails are skipped automatically

This ensures **idempotent execution** without maintaining a separate database.

---

## ⚠️ Handling Google Sheets Limitations

Google Sheets enforces a **50,000 character limit per cell**.  
To prevent runtime failures caused by long email bodies (such as newsletters or automated alerts), the system:
- Safely **truncates email content** to a predefined limit
- Preserves meaningful information while ensuring stability

---

## ▶️ How to Run the Project

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/gmail-to-sheets-automation.git
   cd gmail-to-sheets-automation
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Add your OAuth credentials:

Place credentials.json inside the credentials/ folder

Update config.py with your Google Sheet ID

Run the application:

bash
Copy code
python src/main.py

👩‍💻 Author
Sahana K Katenahalli
