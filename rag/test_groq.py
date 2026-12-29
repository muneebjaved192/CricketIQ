from pathlib import Path
import os
from dotenv import load_dotenv
from groq import Groq

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Explain PSL cricket in two simple sentences."
        }
    ],
    temperature=0.3
)

print("\n===== GROQ AI RESPONSE =====")
print(response.choices[0].message.content)