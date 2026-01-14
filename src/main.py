import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.gmail_service import (
    get_gmail_service,
    fetch_unread_emails,
    mark_as_read
)
from src.email_parser import parse_email
from src.sheets_service import get_sheets_service, append_row
from config import SCOPES, SPREADSHEET_ID, SHEET_NAME


def main():
    gmail_service, creds = get_gmail_service(SCOPES)
    sheets_service = get_sheets_service(creds)

    messages = fetch_unread_emails(gmail_service)
    print(f"Unread emails found: {len(messages)}")

    for msg in messages:
        full_msg = gmail_service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="full"
        ).execute()

        parsed = parse_email(full_msg)

        row = [
            parsed["from"],
            parsed["subject"],
            parsed["date"],
            parsed["content"]
        ]

        append_row(
            sheets_service,
            SPREADSHEET_ID,
            SHEET_NAME,
            row
        )

        mark_as_read(gmail_service, msg["id"])

    print("✅ Emails successfully logged to Google Sheets.")


if __name__ == "__main__":
    main()
