from flask import Flask, request, render_template


app = Flask(__name__)

@app.route("/")
def home():
    engines = ["Unity", "Unreal Engine", "Godot", ]

    return render_template(
    "index.html",
    assistant_name="KO Game Dev Assistant",
    engines = engines
    )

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
