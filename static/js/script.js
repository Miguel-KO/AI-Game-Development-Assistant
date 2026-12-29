
let isFirstMessage = true;

let conversationHistory = [];


const chatForm = document.querySelector(".chat-form");
const messageInput = document.querySelector(".chat-form textarea");
const chatWindow = document.querySelector(".chat-window");

// Handle message submission
chatForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const userMessage = messageInput.value.trim();

    if (userMessage === "") {
        return;
    }


    conversationHistory.push({
    role: "user",
    content: userMessage
    });

    // Display the user's message
    const messageElement = document.createElement("div");
    messageElement.classList.add("user-message");
    messageElement.textContent = userMessage;

    chatWindow.appendChild(messageElement);

    // Clear input
    messageInput.value = "";

    try {
        // Send message to Flask
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
           body: JSON.stringify({
            message: userMessage,
            is_first_message: isFirstMessage,
            conversation_history: conversationHistory
            })
        });

        const data = await response.json();

        conversationHistory.push({
        role: "assistant",
        content: data.reply
        });

        // Display the assistant's response
        const assistantMessage = document.createElement("div");
        assistantMessage.classList.add("assistant-message");

        // Convert Markdown into HTML and clean it
        const formattedReply = marked.parse(data.reply);
        assistantMessage.innerHTML = DOMPurify.sanitize(formattedReply);

chatWindow.appendChild(assistantMessage);

        // The next message is no longer the first message
        isFirstMessage = false;

    } catch (error) {
        console.error("Error:", error);

        const errorMessage = document.createElement("div");
        errorMessage.classList.add("assistant-message");
        errorMessage.textContent = "Something went wrong. Please try again.";

        chatWindow.appendChild(errorMessage);
    }
});

// Enter to send, Shift + Enter for a new line
messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});
