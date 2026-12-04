# Student Academic Record Management System

A beginner-friendly Python project built with Streamlit, SQLite, and Pandas.

## Features
- Create student records
- View all student records
- Update an existing record
- Delete a record with confirmation
- Download student records as CSV
- SQLite database is created automatically

## Student fields
- Student ID (unique)
- Name
- Course
- Semester
- Marks (0–100)

## Run in VS Code

1. Install Python.
2. Open this folder in VS Code.
3. Open **Terminal → New Terminal**.
4. (Optional) Create and activate a virtual environment:

   Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

6. Start the application:
   ```bash
   streamlit run app.py
   ```

The app opens in your browser, usually at http://localhost:8501.

## Database
The `students.db` SQLite database file is generated automatically in this folder when the app starts. You do not need to create it manually.
