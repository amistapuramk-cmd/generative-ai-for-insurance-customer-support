const box = document.getElementById("messages");
const input = document.getElementById("input");
let history = [];

function add(role, text, escalate=false) {
  const d = document.createElement("div");
  d.className = `msg ${role}` + (escalate ? " escalate" : "");
  d.textContent = text;
  box.appendChild(d);
  box.scrollTop = box.scrollHeight;
  return d;
}

async function send(text) {
  text = (text || input.value).trim();
  if (!text) return;
  input.value = "";
  add("user", text);
  const typing = add("bot", "…");
  try {
    const r = await fetch("/api/chat", {method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: text, history})});
    const data = await r.json();
    typing.remove();
    add("bot", data.reply, data.escalate);
    history.push({role: "user", content: text}, {role: "assistant", content: data.reply});
  } catch (e) {
    typing.textContent = "Network error. Please try again.";
  }
}

document.getElementById("send").onclick = () => send();
input.addEventListener("keydown", e => { if (e.key === "Enter") send(); });
document.querySelectorAll(".chip").forEach(c => c.onclick = () => send(c.textContent));
add("bot", "Hi! I'm Insura. I can help with claims, premiums, renewals and policy questions. How can I help?");
