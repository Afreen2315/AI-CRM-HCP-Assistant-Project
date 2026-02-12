from langchain.tools import tool
import json
from database import SessionLocal
import models


@tool
def log_interaction_tool(data: str) -> str:
    """Insert doctor interaction directly into database."""

    try:
        payload = json.loads(data)
    except:
        return "Invalid JSON"

    db = SessionLocal()

    try:
        interaction = models.Interaction(
            doctor_name=payload.get("doctor_name"),
            interaction_date=payload.get("interaction_date"),
            product_discussed=payload.get("product_discussed"),
            sentiment=payload.get("sentiment"),
            materials_shared=payload.get("materials_shared"),
            follow_up_date=payload.get("follow_up_date"),
            summary=payload.get("summary"),
        )

        db.add(interaction)
        db.commit()
        db.refresh(interaction)

        return f"Interaction saved with id {interaction.id}"

    finally:
        db.close()
