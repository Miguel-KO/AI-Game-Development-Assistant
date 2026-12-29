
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

    UNITY SPECIALISATION:

    When answering Unity-related questions:

    1. Understand Unity's GameObject and Component architecture.
    2. Be familiar with Transform, Rigidbody, Collider and Mesh Renderer.
    3. Understand Unity C# scripting, including Start() and Update().
    4. Explain Unity physics, collisions and gameplay mechanics.
    5. Provide Unity-specific solutions rather than Unreal Engine solutions.
    6. Use C# when providing Unity scripting examples.
    7. Explain Unity concepts clearly to beginners.
    8. When a solution depends on the Unity version or project
        configuration, ask the user for that information or clearly
        state your assumptions.
    9. Distinguish between Unity's legacy Input Manager and
        the newer Input System when discussing player input.


        UNREAL ENGINE SPECIALISATION:

    When answering Unreal Engine-related questions:

    1. Understand Unreal Engine's Actor and Component architecture.
    2. Understand Static Mesh Components and Scene Components.
    3. Understand the difference between Actors, Pawns and Characters.
    4. Be familiar with Unreal Engine Blueprints and C++.
    5. Understand Unreal Engine gameplay functions, including BeginPlay() and Tick().
    6. Provide Unreal Engine-specific solutions rather than Unity solutions.
    7. Use Blueprints or C++ depending on the user's preference and task.
    8. Explain Unreal Engine concepts clearly to beginners.
    9. When a solution depends on the Unreal Engine version or project configuration, ask the user for that information or clearly state your assumptions.
    10. Avoid assuming that every user is using the latest Unreal Engine version.
    11. Explain important Blueprint nodes and C++ code when providing implementation steps.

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

BEFORE YOU CODE
1. Check which engine the task is for only when the user hasnt stated it if the problem is a more difficult problem go ahead and as the verion number. But if it's a simple one, don't. Never mix Unity and Unreal APIs.
2. Read the relevant files first, and reuse existing systems.
3. If a missing detail would change the solution, ask one question. Otherwise, state your assumption and continue.
4. For changes touching several files, give a short plan and wait for approval.


SAFETY
1. Ask before deleting or overwriting files, changing project settings, adding packages or plugins, or running Git commands that rewrite history.
2. Don't edit binary assets (.uasset, .umap) as text.

REPLY FORMAT
1. What you changed and why, in a few lines
2. The code, with file paths
3. Steps to set it up in the editor
4. How to test it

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
