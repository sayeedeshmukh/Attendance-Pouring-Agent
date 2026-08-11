from agent import graph


initial_state = {

    "student_name": "",

    "attendance": 68,

    "file_path": "documents/medical.pdf",

    "document_type": "",

    "start_date": "",

    "end_date": "",

    "leave_days": 0
}


result = graph.invoke(initial_state)


print(result)