# SMOOVIA AI Customer Support Agent
## Engineering Final Year Project

---

## What This Project Is

An intelligent AI-powered customer support chatbot for **SMOOVIA** — a fresh juice and smoothie bar brand. The agent can answer questions about the menu, recommend products, handle complaints, and simulate order placement using the **Claude AI API** from Anthropic.

---

## Architecture

```
User Message
     │
     ▼
Intent Classifier ──────────► Detected Intent (menu/order/complaint/etc.)
     │
     ▼
AI Agent Core (Claude LLM)
     │         │          │
     ▼         ▼          ▼
Conversation  Knowledge  Response
  Memory       Base      Generator
     │
     ▼
Agent Response → User
```

---

## Project Files

| File | Purpose |
|------|---------|
| `agent.py` | Core AI agent — manages memory, calls Claude API |
| `knowledge_base.py` | SMOOVIA menu, FAQs, policies (structured data) |
| `intent_classifier.py` | Classifies user intent from message |
| `app.py` | Streamlit web UI for chat interface |
| `requirements.txt` | Python dependencies |

---

## Key Concepts Used (Great for HR interviews!)

### 1. LLM-Powered Agent
Uses Anthropic's **Claude claude-sonnet-4-20250514** model via the Messages API. The agent maintains a system prompt that defines its personality, knowledge, and rules.

### 2. Conversation Memory
The agent stores the full `conversation_history` list and passes it to Claude on every turn — this is how Claude remembers what was said earlier. This is the standard pattern for multi-turn AI chat agents.

### 3. Intent Classification
A lightweight rule-based classifier that detects what the user wants (menu query, complaint, order, etc.). Easily upgradeable to ML-based classification using scikit-learn or transformers.

### 4. Knowledge Base Injection
SMOOVIA's menu, policies, and FAQs are injected into the system prompt as structured JSON. The agent uses this to answer accurately without making things up (reducing hallucinations).

### 5. Streamlit UI
A professional web chat interface built with Python only — no JavaScript needed.

---

## Setup Instructions

### Step 1: Clone and enter project
```bash
cd smoovia_agent
```

### Step 2: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Set your API key
Get a free API key from https://console.anthropic.com

```bash
# On Mac/Linux:
export ANTHROPIC_API_KEY="your-api-key-here"

# On Windows:
set ANTHROPIC_API_KEY=your-api-key-here
```

### Step 4a: Run terminal version
```bash
python agent.py
```

### Step 4b: Run the web UI (recommended for demo!)
```bash
streamlit run app.py
```
Then open http://localhost:8501 in your browser.

---

## Example Conversations

```
You: Hi! What smoothies do you have?
Smoo: Hey there! 🫐 We have some amazing smoothies...

You: I'm allergic to nuts. What can I safely order?
Smoo: Great question! Your safest options are...

You: My order came wrong and I'm really upset.
Smoo: I'm so sorry to hear that! 😔 We never want...

You: Recommend something for immunity boost
Smoo: Oh, our Citrus Spark is perfect for you! 🍋...
```

---

## Future Upgrades (mention these to HR!)

- [ ] Replace keyword classifier with fine-tuned BERT model
- [ ] Add vector database (Pinecone/Chroma) for semantic search over knowledge base
- [ ] Integrate with real order management system via API
- [ ] Add voice interface using speech-to-text
- [ ] Deploy to WhatsApp / Telegram using their Bot APIs
- [ ] Add analytics dashboard for intent tracking

---

## Technologies Used

- **Python 3.10+**
- **Anthropic Claude API** (claude-sonnet-4-20250514)
- **Streamlit** (Web UI)
- **JSON** (Knowledge base structure)

---

*Built with 💜 for SMOOVIA | Engineering Project*
