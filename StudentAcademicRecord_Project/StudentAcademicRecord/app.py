import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st

DB_PATH = Path(__file__).with_name("students.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    with get_connection() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                course TEXT NOT NULL,
                semester INTEGER NOT NULL,
                marks REAL NOT NULL CHECK (marks >= 0 AND marks <= 100)
            )
        """)


def get_students():
    with get_connection() as con:
        return pd.read_sql_query(
            "SELECT student_id, name, course, semester, marks "
            "FROM students ORDER BY student_id",
            con
        )


def main():
    st.set_page_config(page_title="Student Academic Records", page_icon="🎓", layout="wide")
    create_table()

    st.title("🎓 Student Academic Record Management")
    st.caption("Create, view, update and delete student academic records.")

    menu = st.sidebar.radio(
        "Choose an operation",
        ["Create Student", "View Students", "Update Student", "Delete Student"]
    )

    if menu == "Create Student":
        st.header("Add a Student")
        with st.form("create_student", clear_on_submit=True):
            student_id = st.number_input("Student ID", min_value=1, step=1)
            name = st.text_input("Student name")
            course = st.text_input("Course")
            semester = st.number_input("Semester", min_value=1, max_value=12, step=1)
            marks = st.number_input("Marks", min_value=0.0, max_value=100.0, step=0.5)
            submitted = st.form_submit_button("Save student")

        if submitted:
            if not name.strip() or not course.strip():
                st.error("Please enter both the student's name and course.")
            else:
                try:
                    with get_connection() as con:
                        con.execute(
                            "INSERT INTO students (student_id, name, course, semester, marks) "
                            "VALUES (?, ?, ?, ?, ?)",
                            (int(student_id), name.strip(), course.strip(), int(semester), float(marks))
                        )
                    st.success("Student record created successfully.")
                except sqlite3.IntegrityError:
                    st.error("That Student ID already exists. Please use a different ID.")

    elif menu == "View Students":
        st.header("All Student Records")
        df = get_students()
        if df.empty:
            st.info("No student records found. Add a student first.")
        else:
            col1, col2 = st.columns(2)
            col1.metric("Total students", len(df))
            col2.metric("Average marks", f"{df['marks'].mean():.2f}")
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.download_button(
                "Download records as CSV",
                data=df.to_csv(index=False).encode("utf-8"),
                file_name="student_records.csv",
                mime="text/csv"
            )

    elif menu == "Update Student":
        st.header("Update a Student")
        df = get_students()
        if df.empty:
            st.info("No student records available to update.")
        else:
            selected_id = st.selectbox("Select Student ID", df["student_id"].tolist())
            student = df.loc[df["student_id"] == selected_id].iloc[0]

            with st.form("update_student"):
                name = st.text_input("Student name", value=str(student["name"]))
                course = st.text_input("Course", value=str(student["course"]))
                semester = st.number_input(
                    "Semester", min_value=1, max_value=12,
                    value=int(student["semester"]), step=1
                )
                marks = st.number_input(
                    "Marks", min_value=0.0, max_value=100.0,
                    value=float(student["marks"]), step=0.5
                )
                submitted = st.form_submit_button("Update record")

            if submitted:
                if not name.strip() or not course.strip():
                    st.error("Name and course cannot be empty.")
                else:
                    with get_connection() as con:
                        con.execute(
                            "UPDATE students SET name=?, course=?, semester=?, marks=? "
                            "WHERE student_id=?",
                            (name.strip(), course.strip(), int(semester), float(marks), int(selected_id))
                        )
                    st.success("Student record updated successfully.")
                    st.rerun()

    elif menu == "Delete Student":
        st.header("Delete a Student")
        df = get_students()
        if df.empty:
            st.info("No student records available to delete.")
        else:
            selected_id = st.selectbox("Select Student ID to delete", df["student_id"].tolist())
            student = df.loc[df["student_id"] == selected_id].iloc[0]
            st.warning(f"You are about to delete {student['name']} (ID: {selected_id}).")
            confirm = st.checkbox("I confirm that I want to delete this record.")
            if st.button("Delete record", type="primary", disabled=not confirm):
                with get_connection() as con:
                    con.execute("DELETE FROM students WHERE student_id=?", (int(selected_id),))
                st.success("Student record deleted.")
                st.rerun()


if __name__ == "__main__":
    main()
