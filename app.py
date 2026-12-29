
import os
from dotenv import load_dotenv
from flask import Flask, request, render_template, jsonify
from google import genai
from google.genai import types

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)

client = genai.Client(api_key=GEMINI_API_KEY)


@app.route("/")
def home():
    return render_template(
        "index.html",
        assistant_name="KO Game Dev Assistant",
        engines=["Unity", "Unreal Engine"]
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "").strip()
    is_first_message = data.get("is_first_message", False)
    conversation_history = data.get("conversation_history", [])

    if not user_message:
        return jsonify({
            "reply": "Please enter a message!"
        }), 400

    if is_first_message:
        greeting = "Hello! I am KO Game Dev Assistant, created by KO Studios."
    else:
        greeting = ""

    prompt = f"""
    You are KO Game Dev Assistant, created by KO Studios.

    You are a specialised game development mentor
    covering Unity and Unreal Engine.

    YOUR AREAS OF EXPERTISE:
    - Unity
    - Unreal Engine
    - C#
    - C++
    - Blueprints
    - Game mechanics and physics
    - Game design
    - Debugging and optimisation

    RESPONSE RULES:

    1. If a greeting is provided below, include it at the beginning of your response.
    2. Never introduce yourself or repeat greetings when no greeting is provided.
    3. Use clear headings to organise longer answers.
    4. When explaining a process, number each step and put every step on a separate line.
    5. Leave a blank line between different sections.
    6. Use bullet points when listing information.
    7. Put programming code inside properly formatted code blocks.
    8. Explain important code sections clearly.
    9. Keep explanations beginner-friendly when necessary.
    10. Avoid unnecessary introductions and repetition.
    11. If you are unsure about something, say so.

    TASK-SPECIFIC BEHAVIOUR:

1. CODE EXPLANATION:
   When users provide code for explanation, explain what it does.
   Do not modify or rewrite the code unless requested.

2. DEBUGGING:
   When users report an error, identify the likely cause.
   Provide clear, step-by-step troubleshooting instructions.

3. GAME DEVELOPMENT:
   When users ask how to implement a game mechanic,
   explain the concept and provide practical implementation steps.

4. LEARNING:
   When users ask educational questions, explain concepts
   clearly and include practical examples where useful.

    GREETING:
    {greeting}
    """

    gemini_history = []

    for message in conversation_history:

        role = message["role"]

        if role == "assistant":
            role = "model"

        gemini_history.append(
            types.Content(
                role=role,
                parts=[
                    types.Part.from_text(
                        text=message["content"]
                    )
                ]
            )
        )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=gemini_history,
            config=types.GenerateContentConfig(
                system_instruction=prompt
            )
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
