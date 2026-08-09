from typing import TypedDict


class AgentState(TypedDict):

    student_name: str
    attendance: float
    file_path: str

    document_type: str
    start_date: str
    end_date: str
    leave_days: int

    recommendation: str
    reason: str