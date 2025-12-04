const chatButton = document.getElementById("chatbot-button");
const chatWindow = document.getElementById("chat-window");
const closeChat = document.getElementById("close-chat");
const sendBtn = document.getElementById("send-btn");
const input = document.getElementById("user-input");
const msgBox = document.getElementById("messages");

// --- CAMBIO AQUÍ: Lógica de alternar (Toggle) ---
chatButton.onclick = () => {
    if (chatWindow.style.display === "flex") {
        chatWindow.style.display = "none";
    } else {
        chatWindow.style.display = "flex";
        input.focus();
    }
};

// Botón "X" para cerrar explícitamente
closeChat.onclick = () => {
    chatWindow.style.display = "none";
};

// Botón enviar
sendBtn.onclick = () => sendMessage();

// Enviar con Enter
input.addEventListener("keypress", function(e) {
    if (e.key === "Enter") sendMessage();
});

function sendMessage() {
    const text = input.value.trim();
    if (text === "") return;

    addMessage("usuario", text);
    input.value = "";

    fetch("/chatbot", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mensaje: text })
    })
    .then(res => {
        if (!res.ok) throw new Error("Error en respuesta");
        return res.json();
    })
    .then(data => addMessage("bot", data.respuesta))
    .catch(() => addMessage("bot", "Error al conectar."));
}

function addMessage(sender, text) {
    const div = document.createElement("div");
    div.className = sender === "bot" ? "msg-bot" : "msg-user";
    div.textContent = text;
    msgBox.appendChild(div);
    msgBox.scrollTop = msgBox.scrollHeight;
}