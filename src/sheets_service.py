from googleapiclient.discovery import build


def get_sheets_service(credentials):
    return build("sheets", "v4", credentials=credentials)


def append_row(service, spreadsheet_id, sheet_name, row_data):
    body = {
        "values": [row_data]
    }

    service.spreadsheets().values().append(
        spreadsheetId=spreadsheet_id,
        range=sheet_name,
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body=body
    ).execute()
