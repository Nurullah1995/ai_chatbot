from flask import Flask
from routes.webhook import webhook
from database import Base, engine
from config import PAGE_ACCESS_TOKEN
app = Flask(__name__)

Base.metadata.create_all(bind=engine)

app.register_blueprint(webhook)

@app.route("/")
def home():
    return "AI Chatbot Running"

if __name__ == "__main__":
    app.run(port=5000)