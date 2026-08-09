from agent import graph


initial_state = {

    "student_name": "",

    "attendance": 68,

    "file_path": "documents/medical.pdf",

    "document_type": "",

    "start_date": "",

    "end_date": "",

    "leave_days": 0,

    "recommendation": "",

    "reason": ""
}


result = graph.invoke(initial_state)


print("\n========================")
print("FINAL STATE")
print("========================")

print(result)