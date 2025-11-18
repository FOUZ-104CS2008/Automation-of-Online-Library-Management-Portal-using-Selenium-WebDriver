import pandas as pd
import os

# Define the Excel file path
excel_file = "books.xlsx"

# Check if the file exists
if not os.path.exists(excel_file):
    print("⚠️ books.xlsx not found — creating a new one...")
    # Create a new empty file with standard columns
    df = pd.DataFrame(columns=["USN", "Book Title", "Issue Date", "Return Date"])
    df.to_excel(excel_file, index=False)
    print("✅ Empty books.xlsx file created.")
else:
    try:
        # Create an empty DataFrame with same columns
        empty_df = pd.DataFrame(columns=["USN", "Book Title", "Issue Date", "Return Date"])

        # Overwrite the existing Excel file
        empty_df.to_excel(excel_file, index=False)
        print("✅ All book records deleted successfully from books.xlsx")

    except PermissionError:
        print("❌ PermissionError: Please close books.xlsx if it's open in Excel and run this again.")
