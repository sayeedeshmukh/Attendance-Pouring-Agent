import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

file = client.files.upload(
    file="documents/medical.pdf"
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=[
        file,
        """
        Read this medical certificate.

        Tell me:
        1. Student name
        2. Document type
        3. Start date
        4. End date
        5. Number of leave days

        If something is not present, say "Not found".
        """
    ]
)

print(response.text)