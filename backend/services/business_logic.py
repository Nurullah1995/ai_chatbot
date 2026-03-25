from services.ai_service import generate_reply

def process_message(text):
    t = text.lower()

    if "price" in t:
        return "Price is 500 BDT"

    if "delivery" in t:
        return "Delivery inside Dhaka: 60 BDT"

    if "order" in t:
        return "Please send: Name, Address, Phone"

    return generate_reply(text)