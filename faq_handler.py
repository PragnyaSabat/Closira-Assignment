import google.generativeai as genai
import json
import os

genai.configure(api_key=os.getenv("AIzaSyCuTvdK0QZDvlesfbfbLWgzT8ONEVNkf1o"))

model = genai.GenerativeModel("gemini-flash-latest")

def answer_question(user_message, sop_data, system_prompt):

    prompt = f"""
    {system_prompt}

    SOP DATA:
    {json.dumps(sop_data, indent=2)}

    CUSTOMER MESSAGE:
    {user_message}

    Rules:
    - Answer ONLY from SOP.
    - Never hallucinate.
    - If answer unavailable, escalate politely.
    """

    response = model.generate_content(prompt)

    return response.text