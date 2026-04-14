import os
from groq import Groq
from knowledge_base import SMOOVIA_KNOWLEDGE
from intent_classifier import classify_intent
import json

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are Smoo 🫐, AI agent for SMOOVIA smoothie bar in India.
Menu: Berry Bliss ₹220, Green Glow ₹240, Strawberry Surge ₹210, Citrus Spark ₹190, Mango Madness ₹230.
Locations: Bangalore 7am-10pm, Mumbai 8am-10pm. Delivery via Swiggy/Zomato.
Loyalty: Every 10th smoothie free. Refund within 30 mins. Zero added sugar always.
Be short, friendly, use emojis. Only answer about SMOOVIA."""

history = [{"role": "system", "content": SYSTEM_PROMPT}]

def chat(user_message):
    intent = classify_intent(user_message)
    print(f"[Intent: {intent}]")
    history.append({"role": "user", "content": user_message})
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history,
        max_tokens=150,
        temperature=0.7
    )
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    return reply

print("=" * 40)
print("  🫐 Smoo is ready! Type quit to exit.")
print("=" * 40)

while True:
    user_input = input("\nYou: ").strip()
    if not user_input: continue
    if user_input.lower() == "quit":
        print("Goodbye! Stay fresh! 🫐")
        break
    if user_input.lower() == "reset":
        history.clear()
        history.append({"role": "system", "content": SYSTEM_PROMPT})
        print("Smoo 🫐: Fresh start!")
        continue
    print(f"\nSmoo 🫐: {chat(user_input)}")