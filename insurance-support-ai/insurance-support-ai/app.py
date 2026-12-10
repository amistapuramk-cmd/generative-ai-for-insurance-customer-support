from dotenv import load_dotenv
load_dotenv()
from flask import Flask, jsonify, render_template, request
from chatbot import InsuranceChatbot

app = Flask(__name__)
bot = InsuranceChatbot()

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(force=True, silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify(error="Message is required"), 400
    try:
        return jsonify(bot.reply(data.get("history", []), message))
    except Exception as exc:
        app.logger.exception("chat failed")
        return jsonify(reply="Sorry, something went wrong. Please try again or call 1-800-555-0100.",
                       escalate=True, error=str(exc)), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
