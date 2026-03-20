const API_BASE = "http://127.0.0.1:8000";

document.addEventListener("DOMContentLoaded", () => {

  const chatBox = document.getElementById("chatBox");
  const chatInput = document.querySelector("main input[type='text']");
  const pdfInput = document.getElementById("fileUpload");
  const sendBtn = document.querySelector("main button");

  const appendMessage = (text, isUser = true) => {

    const placeholder = document.getElementById("placeholderText");

    if (placeholder) {
      placeholder.remove(); // 🔥 REMOVE instead of hide
      chatBox.classList.remove("items-center", "justify-center");
    }

    const msgEl = document.createElement("div");

    msgEl.className = isUser
      ? "bg-blue-500 text-white rounded p-2 mb-2 self-end max-w-xs break-words"
      : "bg-gray-200 text-gray-800 rounded p-2 mb-2 self-start max-w-xs break-words";

    msgEl.textContent = text;

    chatBox.appendChild(msgEl);
    chatBox.scrollTop = chatBox.scrollHeight;
  };

  // =========================
  // FILE UPLOAD → BACKEND
  // =========================
  pdfInput.addEventListener("change", async () => {
    const file = pdfInput.files[0];
    if (!file) return;

    appendMessage(`Uploading: ${file.name}`, false);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch(`${API_BASE}/upload`, {
        method: "POST",
        body: formData
      });

      const data = await res.json();
      appendMessage(`✅ ${data.message}`, false);

    } catch (err) {
      appendMessage("❌ Upload failed", false);
    }
  });

  // =========================
  // CHAT → BACKEND
  // =========================
  const sendMessage = async () => {
    const message = chatInput.value.trim();
    if (!message) return;

    appendMessage(message, true);
    chatInput.value = "";

    appendMessage("⏳ Thinking...", false);

    try {
      const res = await fetch(`${API_BASE}/query`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ question: message })
      });

      const data = await res.json();

      // Remove "thinking..."
      chatBox.lastChild.remove();

      appendMessage(data.answer, false);

    } catch (err) {
      chatBox.lastChild.remove();
      appendMessage("❌ Error contacting AI", false);
    }
  };

  sendBtn.addEventListener("click", sendMessage);
  chatInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") sendMessage();
  });

});