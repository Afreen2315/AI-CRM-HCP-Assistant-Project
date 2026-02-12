import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

# LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

SYSTEM_PROMPT = """
You are an information extraction system.

Extract doctor visit details from the user's message.

Return ONLY valid JSON.
Do NOT write explanations.
Do NOT add text before or after JSON.

Required JSON format:

{
 "doctor_name": "",
 "interaction_date": "",
 "product_discussed": "",
 "sentiment": "",
 "materials_shared": "",
 "follow_up_date": "",
 "summary": ""
}

Rules:
- If date missing → write "today"
- sentiment must be "positive" or "negative"
- If material not mentioned → write "none"
"""

def run_agent(user_message: str):

    response = llm.invoke([
        HumanMessage(content=SYSTEM_PROMPT + "\n\nUser Message:\n" + user_message)
    ])

    text = response.content

    # -------- CLEAN JSON (VERY IMPORTANT) --------
    start = text.find("{")
    end = text.rfind("}") + 1

    if start != -1 and end != -1:
        return text[start:end]

    return "{}"
