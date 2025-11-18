from flask import Flask, render_template, request, redirect
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)
excel_file = "books.xlsx"

# Create Excel file if it doesn’t exist
if not os.path.exists(excel_file):
    df = pd.DataFrame(columns=["USN", "Book Title", "Date", "Action"])
    df.to_excel(excel_file, index=False)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/issue', methods=['GET', 'POST'])
def issue_book():
    if request.method == 'POST':
        usn = request.form['usn']
        title = request.form['title']
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Auto date

        df = pd.read_excel(excel_file)
        new_entry = pd.DataFrame([[usn, title, date, "Issued"]],
                                 columns=df.columns)
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_excel(excel_file, index=False)

        return redirect('/')
    return render_template('issue.html')

@app.route('/return', methods=['GET', 'POST'])
def return_book():
    if request.method == 'POST':
        usn = request.form['usn']
        title = request.form['title']
        date = request.form['date']  # Manual entry from user

        df = pd.read_excel(excel_file)
        new_entry = pd.DataFrame([[usn, title, date, "Returned"]],
                                 columns=df.columns)
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_excel(excel_file, index=False)

        return redirect('/')
    return render_template('return.html')

if __name__ == '__main__':
    app.run(debug=True)
