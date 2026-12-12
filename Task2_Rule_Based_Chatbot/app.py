
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_message = request.json["message"]

    message = user_message.lower().strip()

    if "hello" in message or "hi" in message:
        reply = "Hello! Nice to meet you."

    elif "how are you" in message:
        reply = "I am fine! How can I help you?"

    elif "python" in message:
        reply = "Python is a beginner-friendly programming language."

    elif "ai" in message:
        reply = "AI stands for Artificial Intelligence."

    elif "bye" in message:
        reply = "Goodbye! Have a nice day."

    else:
        reply = "Sorry, I don't understand. Please try another question."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
