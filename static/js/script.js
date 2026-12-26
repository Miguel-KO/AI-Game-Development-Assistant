
const chatForm = document.querySelector(".chat-form");
const messageInput = document.querySelector(".chat-form textarea");
const chatWindow = document.querySelector(".chat-window");

chatForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const userMessage = messageInput.value.trim();

    if (userMessage === "") {
        return;
    }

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
                message: userMessage
            })
        });

        const data = await response.json();

        // Display Flask's response
        const assistantMessage = document.createElement("div");
        assistantMessage.classList.add("assistant-message");
        assistantMessage.textContent = data.reply;

        chatWindow.appendChild(assistantMessage);

    } catch (error) {
        console.error("Error:", error);
    }
});

// Enter to send, Shift + Enter for a new line
messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});
