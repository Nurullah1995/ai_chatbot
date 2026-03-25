from flask import Blueprint, request
from config import VERIFY_TOKEN
from services.facebook_service import send_message
from services.business_logic import process_message

webhook = Blueprint("webhook", __name__)

@webhook.route("/webhook", methods=["GET", "POST"])
def handle_webhook():
    if request.method == "GET":
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")

        if token == VERIFY_TOKEN:
            return challenge
        return "Invalid token"

    data = request.json

    for entry in data.get("entry", []):
        for msg in entry.get("messaging", []):
            sender_id = msg["sender"]["id"]

            if "message" in msg:
                text = msg["message"].get("text", "")
                reply = process_message(text)
                send_message(sender_id, reply)

    return "ok"