import os
import json
from dotenv import load_dotenv
from google import genai

from state import AgentState


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def read_document(state: AgentState):

    print("\nReading document...")

    file = client.files.upload(
        file=state["file_path"]
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash",

        contents=[
            file,

            """
            Read this student leave document.

            Extract the following information:

            1. Student name
            2. Document type
            3. Start date
            4. End date
            5. Number of leave days

            Return ONLY JSON.

            Use exactly this format:

            {
                "student_name": "",
                "document_type": "",
                "start_date": "",
                "end_date": "",
                "leave_days": 0
            }

            If information is missing, use an empty string.
            """
        ]
    )

    print("\nGemini response:")
    print(response.text)

    # Remove markdown code fences if Gemini adds them
    text = response.text.strip()

    if text.startswith("```json"):
        text = text[7:]

    if text.endswith("```"):
        text = text[:-3]

    text = text.strip()

    # Convert Gemini's JSON text into Python dictionary
    data = json.loads(text)

    # Put Gemini's information into LangGraph State
    state["student_name"] = data["student_name"]
    state["document_type"] = data["document_type"]
    state["start_date"] = data["start_date"]
    state["end_date"] = data["end_date"]
    state["leave_days"] = data["leave_days"]

    return state