import os
from dotenv import load_dotenv
from google import genai

from flask import Flask, request, render_template, jsonify

load_dotenv()


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)

app = Flask(__name__)


@app.route("/")
def home():
    engines = ["Unity", "Unreal Engine" ]

    return render_template(
    "index.html",
    assistant_name="KO Game Dev Assistant",
    engines = engines
    )

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({
            "reply": "Please enter a message!"
        }), 400

    # Give Gemini instructions and the user's question
    prompt = f"""
    You are KO Game Dev Assistant, an AI assistant
    specialising in game development.

    You help developers with:
    - Unity
    - Unreal Engine
    - C# programming
    - C++ programming
    - Blueprints
    - Game design and debugging

    Give clear, practical explanations.
    When providing code, explain how it works.

    User's question: {user_message}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return jsonify({
            "reply": response.text
        })

    except Exception as e:
        print("Gemini API error:", e)

        return jsonify({
            "reply": "Sorry, I'm having trouble connecting to Gemini. Please try again."
        }), 502


if __name__ == "__main__":
    app.run(debug=True)