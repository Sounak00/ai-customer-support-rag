const messages = document.getElementById("messages");

document.getElementById("chatBtn").onclick = () => {
  document.getElementById("chatBox").classList.remove("hidden");
  addMessage("Bot", "How may I help you?");
};

function addMessage(sender, text) {
  const div = document.createElement("div");
  div.innerText = sender + ": " + text;
  messages.appendChild(div);
}

async function sendMessage() {
  const input = document.getElementById("input");
  const text = input.value;

  addMessage("You", text);

  const res = await fetch("http://127.0.0.1:8000/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({user_id: 1, message: text})
  });

  const data = await res.json();
  addMessage("Bot", data.reply);
  input.value = "";
}
