
const API_URL = "http://127.0.0.1:8000";

const chatForm = document.getElementById("chat-form");
const messageInput = document.getElementById("message-input");
const chatMessages = document.getElementById("chat-messages");
const sendButton = document.getElementById("send-btn");
const newChatButton = document.getElementById("new-chat-btn");
const statusText = document.getElementById("status");
const chatHistory = document.getElementById("chat-history");

let conversationId = localStorage.getItem("contextai_conversation_id");
let isSending = false;


function showWelcome() {
    chatMessages.innerHTML = `
        <div class="welcome-message">
            <div class="welcome-icon">✦</div>
            <h1>How can I help you today?</h1>
            <p>Ask me anything. Let's start a conversation.</p>
        </div>
    `;
}




function addMessage(text, sender, createdAt = null) {
    const welcome = document.querySelector(".welcome-message");
    if (welcome) welcome.remove();

    const messageElement = document.createElement("div");
    messageElement.classList.add("message");

    if (sender === "user") {
        messageElement.classList.add("user-message");

        // Display the user's actual message
        messageElement.textContent = text;

    } else {
        messageElement.classList.add("ai-message");

        // Format AI responses using Markdown
        if (window.marked && window.DOMPurify) {
            const html = marked.parse(text);
            messageElement.innerHTML = DOMPurify.sanitize(html);
        } else {
            messageElement.textContent = text;
        }
    }

    // Add timestamp
    const timeElement = document.createElement("span");
    timeElement.className = "message-time";

    if (createdAt) {
        const date = new Date(createdAt.replace(" ", "T") + "Z");
        timeElement.textContent = date.toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit"
        });
    } else {
        timeElement.textContent = new Date().toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit"
        });
    }

    messageElement.appendChild(timeElement);

    chatMessages.appendChild(messageElement);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageElement;
}

function showLoading() {
    const loading = document.createElement("div");

    loading.className = "message ai-message loading-message";

    loading.innerHTML = `
        <span>ContextAI is thinking</span>
        <span class="typing-dots">
            <span></span>
            <span></span>
            <span></span>
        </span>
    `;

    chatMessages.appendChild(loading);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return loading;
}


async function refreshHistory() {
    try {
        const response = await fetch(`${API_URL}/conversations`);

        if (!response.ok) {
            throw new Error("Could not load conversation history.");
        }

        const conversations = await response.json();

        chatHistory.innerHTML = "";

        if (conversations.length === 0) {
            chatHistory.innerHTML =
                '<p class="history-empty">No conversations yet</p>';
            return;
        }

        conversations.forEach(conversation => {
            const item = document.createElement("div");
            item.className = "history-item";

            if (conversation.conversation_id === conversationId) {
                item.classList.add("active");
            }

            const title = document.createElement("span");
            title.className = "history-title";
            title.textContent = conversation.title;

            const deleteButton = document.createElement("button");
            deleteButton.className = "delete-chat-btn";
            deleteButton.textContent = "×";
            deleteButton.title = "Delete conversation";

            deleteButton.addEventListener("click", async (event) => {
                event.stopPropagation();
                await removeConversation(conversation.conversation_id);
            });

            item.appendChild(title);
            item.appendChild(deleteButton);

            item.addEventListener("click", () => {
                openConversation(conversation.conversation_id);
            });

            chatHistory.appendChild(item);
        });

    } catch (error) {
        console.error(error);
        chatHistory.innerHTML =
            '<p class="history-empty">Could not load history</p>';
    }
}


async function openConversation(id) {
    try {
        statusText.textContent = "Loading...";

        const response = await fetch(
            `${API_URL}/conversations/${id}/messages`
        );

        if (!response.ok) {
            throw new Error("Could not load this conversation.");
        }

        const data = await response.json();

        conversationId = id;
        localStorage.setItem("contextai_conversation_id", id);

        chatMessages.innerHTML = "";

        if (data.messages.length === 0) {
            showWelcome();
        } else {
            data.messages.forEach(message => {
            addMessage(
              message.content,
              message.role === "user" ? "user" : "ai",
              message.created_at
            );
          });
        }

        await refreshHistory();

    } catch (error) {
        console.error(error);
        alert(error.message);
    } finally {
        statusText.textContent = "Ready";
    }
}


async function removeConversation(id) {
    if (!confirm("Are you sure you want to delete this conversation?")) {
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/chat/${id}`,
            { method: "DELETE" }
        );

        if (!response.ok) {
            throw new Error("Could not delete conversation.");
        }

        if (conversationId === id) {
            conversationId = null;
            localStorage.removeItem("contextai_conversation_id");
            showWelcome();
        }

        await refreshHistory();

    } catch (error) {
        console.error(error);
        alert(error.message);
    }
}


async function sendMessage(message) {
    if (isSending) return;

    isSending = true;
    sendButton.disabled = true;
    statusText.textContent = "Thinking...";

    try {
         const controller = new AbortController();

         const timeoutId = setTimeout(() => {
                controller.abort();
         }, 60000);

         const response = await fetch(`${API_URL}/chat`, {
            signal: controller.signal,
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                conversation_id: conversationId
            })
        });clearTimeout(timeoutId);

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        conversationId = data.conversation_id;

        localStorage.setItem(
            "contextai_conversation_id",
            conversationId
        );

        addMessage(data.reply, "ai");

        await refreshHistory();

    } catch (error) {
       let errorMessage = error.message;

       if (error.name === "AbortError") {
          errorMessage = "The request took too long. Please try again.";
       }

       addMessage(
          "Sorry! " + errorMessage,
          "ai"
       );

    } finally {
        isSending = false;
        sendButton.disabled = false;
        statusText.textContent = "Ready";
        messageInput.focus();
    }
}


chatForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message || isSending) return;

    addMessage(message, "user");
    messageInput.value = "";

    showLoading();

    const loadingMessage =
        chatMessages.querySelector(".loading-message");

    await sendMessage(message);

    if (loadingMessage) {
        loadingMessage.remove();
    }
});


newChatButton.addEventListener("click", function() {
    if (isSending) return;

    conversationId = null;
    localStorage.removeItem("contextai_conversation_id");

    showWelcome();
    refreshHistory();

    statusText.textContent = "Ready";
    messageInput.focus();
});


async function initializeApp() {
    await refreshHistory();

    if (conversationId) {
        await openConversation(conversationId);
    } else {
        showWelcome();
    }

    messageInput.focus();
}


initializeApp();
