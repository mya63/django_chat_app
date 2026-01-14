// [MYA NEW] API Konfiguration
const API = { url: "http://127.0.0.1:8000/api/chat/" };

// [MYA NEW] App Start
window.onload = initApp;

async function initApp() { // [MYA NEW]
  await loadMessages();
}

// [MYA NEW] Nachrichten laden (GET)
async function loadMessages() {
  const res = await fetch(API.url);
  const data = await res.json();
  renderList(data);
}

// [MYA NEW] Nachrichten rendern
function renderList(data) {
  const box = document.getElementById("list");
  box.innerHTML = "";

  for (let i = 0; i < data.length; i++) {
    box.innerHTML += `
      <div class="msg">
        ${escapeHtml(data[i].name)}: ${escapeHtml(data[i].message)}
      </div>
    `;
  }
}

// [MYA NEW] Nachricht senden (POST)
async function sendMessage() {
  const name = getValue("name");
  const message = getValue("message");
  if (!name || !message) return;

  const body = new URLSearchParams({ name, message });

  await fetch(API.url, {
    method: "POST",
    body: body
  });

  setValue("message", "");
  await loadMessages();
}

// [MYA NEW] Helfer
function getValue(id) {
  return (document.getElementById(id).value || "").trim();
}

function setValue(id, value) {
  document.getElementById(id).value = value;
}

function escapeHtml(text) {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}
