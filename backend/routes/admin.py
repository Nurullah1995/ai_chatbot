from flask import Blueprint, jsonify
from database import SessionLocal
from models.order import Order

admin = Blueprint("admin", __name__)

@admin.route("/orders")
def get_orders():
    db = SessionLocal()
    orders = db.query(Order).all()

    return jsonify([
        {"name": o.name, "phone": o.phone}
        for o in orders
    ])