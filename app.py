import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Management", page_icon="🎓")

st.title("🎓 Student Record Management System")
st.write("Perform Create, Read, Update and Delete operations.")

# Initialize student records
if "students" not in st.session_state:
    st.session_state.students = [
        {"Roll No": 101, "Name": "Aman", "Age": 20, "Course": "CSE"},
        {"Roll No": 102, "Name": "Simran", "Age": 21, "Course": "AI"},
        {"Roll No": 103, "Name": "Rahul", "Age": 20, "Course": "IT"}
    ]

students = st.session_state.students

# Create tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "Create Student",
    "View Students",
    "Update Student",
    "Delete Student"
])
# Create Student
with tab1:
    st.subheader("Add New Student")

    roll = st.number_input("Roll No", min_value=1, step=1)
    name = st.text_input("Student Name")
    age = st.number_input("Age", min_value=1, step=1)
    course = st.selectbox("Course", ["CSE", "IT", "AI", "ECE"])

    if st.button("Add Student"):
        students.append({
            "Roll No": roll,
            "Name": name,
            "Age": age,
            "Course": course
        })
        st.success("Student added successfully!")


# View Students
with tab2:
    st.subheader("All Student Records")

    if students:
        df = pd.DataFrame(students)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No student records found.")


# Update Student
with tab3:
    st.subheader("Update Student")

    roll = st.number_input("Enter Roll No", min_value=1, key="update_roll")

    if st.button("Search Student"):
        found = False

        for student in students:
            if student["Roll No"] == roll:
                st.write(student)
                found = True

        if not found:
            st.error("Student not found!")


# Delete Student
with tab4:
    st.subheader("Delete Student")

    roll = st.number_input("Enter Roll No", min_value=1, key="delete_roll")

    if st.button("Delete Student"):
        old_length = len(students)

        students[:] = [
            student for student in students
            if student["Roll No"] != roll
        ]

        if len(students) < old_length:
            st.success("Student deleted successfully!")
        else:
            st.error("Student not found!")