from flask import Flask, render_template, request, jsonify

from chatbot import generate_response
from database import db, ChatHistory

app = Flask(__name__)

# SQLite Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///chatbot.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize Database
db.init_app(app)

# Create Database Tables
with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "")

    if user_message.strip() == "":
        return jsonify({"response": "Please enter a message."})

    bot_reply = generate_response(user_message)

    chat = ChatHistory(
        user_message=user_message,
        bot_response=bot_reply
    )

    db.session.add(chat)
    db.session.commit()

    return jsonify({"response": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)