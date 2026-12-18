from flask import Flask, request


app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to the AI Game Development Assistant!"

@app.route("/about")
def about():
    return "This is an AI assistant for Unity and Unreal Engine developers."

@app.route("/chat", methods = ["GET", "POST"])
def chat():

    if request.method == "GET":
        return "You are viewing the chat endpoint."

    if request.method == "POST":
        user_message = request.form.get("message")

        if not user_message:
            return "Please enter a message!"
        
        return f"You asked: {user_message}"
if __name__ == "__main__":
    app.run(debug=True)
