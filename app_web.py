from flask import Flask, request, jsonify, render_template_string
import os, json, requests
from intent_classifier import classify_intent

app = Flask(__name__)

API_KEY = os.environ.get("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

SYSTEM_PROMPT = """You are Smoo 🫐, friendly AI agent for SMOOVIA smoothie bar in India.
Menu: Berry Bliss ₹220, Green Glow ₹240, Strawberry Surge ₹210, Citrus Spark ₹190, Mango Madness ₹230.
Locations: Bangalore 7am-10pm, Mumbai 8am-10pm. Delivery via Swiggy/Zomato.
Loyalty: Every 10th smoothie free. Refund within 30 mins. Zero added sugar always.
Be short, warm, friendly. Use emojis. Only answer about SMOOVIA."""

conversation_history = [{"role": "system", "content": SYSTEM_PROMPT}]

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SMOOVIA — Smoo AI Chat</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', sans-serif; }
  body { background: #EEEDFE; display: flex; justify-content: center; align-items: center; min-height: 100vh; }
  .app { display: flex; width: 900px; height: 600px; border-radius: 20px; overflow: hidden; box-shadow: 0 20px 60px rgba(83,74,183,0.2); }
  
  .sidebar { width: 240px; background: #26215C; padding: 24px; display: flex; flex-direction: column; gap: 16px; }
  .s-logo { font-size: 22px; font-weight: 700; color: #fff; }
  .s-sub { font-size: 11px; color: #AFA9EC; margin-top: -10px; }
  .s-divider { height: 1px; background: #3C3489; }
  .s-label { font-size: 10px; color: #7F77DD; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 600; }
  .s-item { background: #3C3489; border-radius: 10px; padding: 10px 12px; font-size: 13px; color: #CECBF6; cursor: pointer; transition: background 0.2s; }
  .s-item:hover { background: #534AB7; color: #fff; }
  .s-status { margin-top: auto; display: flex; align-items: center; gap: 8px; font-size: 12px; color: #9FE1CB; }
  .s-dot { width: 8px; height: 8px; border-radius: 50%; background: #1D9E75; animation: pulse 2s infinite; }
  @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.5} }

  .chat { flex: 1; display: flex; flex-direction: column; background: #fff; }
  .chat-header { padding: 16px 20px; border-bottom: 1px solid #EEEDFE; display: flex; align-items: center; gap: 12px; }
  .avatar { width: 42px; height: 42px; border-radius: 50%; background: linear-gradient(135deg,#534AB7,#D4537E); display: flex; align-items: center; justify-content: center; font-size: 20px; }
  .chat-name { font-size: 15px; font-weight: 700; color: #26215C; }
  .chat-online { font-size: 11px; color: #1D9E75; font-weight: 500; }

  .messages { flex: 1; padding: 20px; display: flex; flex-direction: column; gap: 14px; overflow-y: auto; background: #F8F7FF; }
  .msg { display: flex; gap: 10px; align-items: flex-end; animation: fadeUp 0.3s ease; }
  @keyframes fadeUp { from{opacity:0;transform:translateY(8px)} to{opacity:1;transform:translateY(0)} }
  .msg.user { flex-direction: row-reverse; }
  .bubble { max-width: 72%; padding: 12px 16px; border-radius: 18px; font-size: 14px; line-height: 1.6; white-space: pre-wrap; }
  .msg.bot .bubble { background: #EEEDFE; color: #26215C; border-bottom-left-radius: 4px; }
  .msg.user .bubble { background: #534AB7; color: #fff; border-bottom-right-radius: 4px; }
  .msg-av { width: 32px; height: 32px; border-radius: 50%; background: #534AB7; display: flex; align-items: center; justify-content: center; font-size: 14px; flex-shrink: 0; }
  .typing { display: flex; gap: 4px; padding: 14px 16px; }
  .typing span { width: 8px; height: 8px; border-radius: 50%; background: #AFA9EC; animation: bounce 1.2s infinite; }
  .typing span:nth-child(2){animation-delay:0.2s}
  .typing span:nth-child(3){animation-delay:0.4s}
  @keyframes bounce { 0%,80%,100%{transform:translateY(0)} 40%{transform:translateY(-8px)} }

  .quick-btns { display: flex; gap: 8px; flex-wrap: wrap; padding: 0 20px 12px; }
  .qbtn { background: #EEEDFE; color: #534AB7; border: 1px solid #CECBF6; border-radius: 999px; padding: 6px 14px; font-size: 12px; cursor: pointer; transition: all 0.2s; font-weight: 500; }
  .qbtn:hover { background: #534AB7; color: #fff; border-color: #534AB7; }

  .input-row { padding: 14px 20px; border-top: 1px solid #EEEDFE; display: flex; gap: 10px; }
  .chat-input { flex: 1; border: 1.5px solid #CECBF6; border-radius: 999px; padding: 10px 20px; font-size: 14px; outline: none; transition: border 0.2s; }
  .chat-input:focus { border-color: #534AB7; }
  .send-btn { width: 42px; height: 42px; border-radius: 50%; background: #534AB7; border: none; color: #fff; font-size: 18px; cursor: pointer; transition: transform 0.15s, background 0.2s; display: flex; align-items: center; justify-content: center; }
  .send-btn:hover { background: #3C3489; transform: scale(1.08); }
</style>
</head>
<body>
<div class="app">
  <div class="sidebar">
    <div>
      <div class="s-logo">🫐 SMOOVIA</div>
      <div class="s-sub">AI Support Chat</div>
    </div>
    <div class="s-divider"></div>
    <div class="s-label">Quick topics</div>
    <div class="s-item" onclick="quickSend('What smoothies do you have?')">🥤 View Menu</div>
    <div class="s-item" onclick="quickSend('Where are your locations?')">📍 Locations</div>
    <div class="s-item" onclick="quickSend('Do you deliver?')">🚚 Delivery Info</div>
    <div class="s-item" onclick="quickSend('Tell me about your loyalty card')">💜 Loyalty Card</div>
    <div class="s-item" onclick="quickSend('I have a complaint about my order')">😔 Make Complaint</div>
    <div class="s-item" onclick="quickSend('Recommend something healthy for me')">✨ Get Recommendation</div>
    <div class="s-status"><div class="s-dot"></div>Smoo is online</div>
  </div>

  <div class="chat">
    <div class="chat-header">
      <div class="avatar">🫐</div>
      <div>
        <div class="chat-name">Smoo — SMOOVIA Assistant</div>
        <div class="chat-online">● Online — replies instantly</div>
      </div>
    </div>

    <div class="messages" id="messages">
      <div class="msg bot">
        <div class="msg-av">🫐</div>
        <div class="bubble">Hey! I'm Smoo 🫐 — your SMOOVIA assistant! Ask me anything about our fresh smoothies, locations, or orders! 💜</div>
      </div>
    </div>

    <div class="quick-btns">
      <div class="qbtn" onclick="quickSend('What smoothies do you have?')">🥤 Menu</div>
      <div class="qbtn" onclick="quickSend('Where are you located?')">📍 Locations</div>
      <div class="qbtn" onclick="quickSend('Do you deliver?')">🚚 Delivery</div>
      <div class="qbtn" onclick="quickSend('Any deals today?')">🎉 Deals</div>
    </div>

    <div class="input-row">
      <input class="chat-input" id="userInput" placeholder="Ask Smoo anything..." onkeydown="if(event.key==='Enter') sendMessage()" />
      <button class="send-btn" onclick="sendMessage()">➤</button>
    </div>
  </div>
</div>

<script>
function addMessage(text, role) {
  const box = document.getElementById('messages');
  const div = document.createElement('div');
  div.className = 'msg ' + role;
  div.innerHTML = role === 'bot'
    ? '<div class="msg-av">🫐</div><div class="bubble">' + text + '</div>'
    : '<div class="bubble">' + text + '</div>';
  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}

function showTyping() {
  const box = document.getElementById('messages');
  const div = document.createElement('div');
  div.className = 'msg bot'; div.id = 'typing';
  div.innerHTML = '<div class="msg-av">🫐</div><div class="bubble typing"><span></span><span></span><span></span></div>';
  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}

function removeTyping() {
  const t = document.getElementById('typing');
  if(t) t.remove();
}

async function sendMessage() {
  const input = document.getElementById('userInput');
  const text = input.value.trim();
  if(!text) return;
  addMessage(text, 'user');
  input.value = '';
  showTyping();
  const res = await fetch('/chat', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({message: text})
  });
  const data = await res.json();
  removeTyping();
  addMessage(data.reply, 'bot');
}

function quickSend(text) {
  document.getElementById('userInput').value = text;
  sendMessage();
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    intent = classify_intent(user_message)
    print(f"[Intent: {intent}] {user_message}")
    conversation_history.append({"role": "user", "content": user_message})
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    body = {"model": "llama-3.3-70b-versatile", "messages": conversation_history, "max_tokens": 150, "temperature": 0.7}
    r = requests.post(GROQ_URL, headers=headers, json=body)
    data = r.json()
    reply = data["choices"][0]["message"]["content"]
    conversation_history.append({"role": "assistant", "content": reply})
    return jsonify({"reply": reply, "intent": intent})

if __name__ == "__main__":
    print("🫐 SMOOVIA Web Chat starting...")
    print("Open your browser at: http://localhost:5000")
    app.run(debug=True, port=5000)