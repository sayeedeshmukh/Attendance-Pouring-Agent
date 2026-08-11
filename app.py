import streamlit as st
import tempfile
import os

from agent import graph

st.set_page_config(
    page_title="Leave & Pouring Agent",
    page_icon="📄",
    layout="wide"
)


st.title("Leave & Pouring Approval Agent")

st.write(
    "AI-assisted student leave document analysis."
)

st.divider()


st.subheader("Student Information")

col1, col2 = st.columns(2)

with col1:

    student_name = st.text_input(
        "Student Name",
        placeholder="Enter student name"
    )

with col2:

    attendance = st.number_input(
        "Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=68.0
    )


st.subheader("Upload Document")

uploaded_file = st.file_uploader(
    "Upload medical certificate, hackathon proof, internship letter, etc.",
    type=["pdf"]
)


if st.button("Analyze Document", type="primary"):

    if not student_name:

        st.warning(
            "Please enter the student's name."
        )

    elif uploaded_file is None:

        st.warning(
            "Please upload a document."
        )

    else:

        # Save uploaded PDF temporarily

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(
                uploaded_file.getbuffer()
            )

            file_path = temp_file.name


        # Initial LangGraph state

        initial_state = {

            "student_name": student_name,

            "attendance": attendance,

            "file_path": file_path,

            "document_type": "",

            "start_date": "",

            "end_date": "",

            "leave_days": 0
        }


        # Run the agent

        with st.spinner(
            "Reading and analyzing document..."
        ):

            result = graph.invoke(
                initial_state
            )


        # Delete temporary file

        os.remove(file_path)


        st.divider()

        st.subheader("Document Analysis")


        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Document Type",
                result["document_type"]
            )


        with col2:

            st.metric(
                "Leave Days",
                result["leave_days"]
            )


        with col3:

            st.metric(
                "Attendance",
                f'{result["attendance"]}%'
            )


        st.subheader("Student")

        st.write(
            result["student_name"]
        )


        st.subheader("Leave Period")

        st.write(
            f'{result["start_date"]} → '
            f'{result["end_date"]}'
        )