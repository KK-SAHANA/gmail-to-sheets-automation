import base64

MAX_CELL_LENGTH = 10000  # Safe limit for Google Sheets cell


def get_header(headers, name):
    for header in headers:
        if header["name"].lower() == name.lower():
            return header["value"]
    return ""


def decode_body(data):
    if not data:
        return ""
    decoded_bytes = base64.urlsafe_b64decode(data)
    return decoded_bytes.decode("utf-8", errors="ignore")


def extract_email_body(payload):
    # Case 1: Simple email
    if "body" in payload and payload["body"].get("data"):
        return decode_body(payload["body"]["data"])

    # Case 2: Multipart email
    if "parts" in payload:
        for part in payload["parts"]:
            if part.get("mimeType") == "text/plain":
                return decode_body(part["body"].get("data"))

        # Fallback: any available data
        for part in payload["parts"]:
            if part["body"].get("data"):
                return decode_body(part["body"]["data"])

    return ""


def truncate_text(text, limit=MAX_CELL_LENGTH):
    if not text:
        return ""
    return text[:limit]


def clean_text(text):
    return text.replace("&zwnj;", "").strip()


def parse_email(message):
    payload = message["payload"]
    headers = payload["headers"]

    body = extract_email_body(payload)
    body = clean_text(body)
    body = truncate_text(body)

    return {
        "from": get_header(headers, "From"),
        "subject": get_header(headers, "Subject"),
        "date": get_header(headers, "Date"),
        "content": body
    }
