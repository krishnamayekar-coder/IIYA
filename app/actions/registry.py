from app.actions.email import send_email
from app.actions.whatsapp import send_whatsapp

def execute(intent):
    if intent["intent"] == "send_email":
        send_email(
            intent["to"],
            intent.get("subject", ""),
            intent["message"]
        )
        return "Email sent."

    if intent["intent"] == "send_whatsapp":
        send_whatsapp(intent["to"], intent["message"])
        return "WhatsApp message sent."

    return None
