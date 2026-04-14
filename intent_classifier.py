def classify_intent(message):
    message = message.lower()
    
    if any(word in message for word in ["menu", "smoothie", "juice", "price", "cost", "ingredients", "what do you have"]):
        return "menu_query"
    
    elif any(word in message for word in ["order", "buy", "want", "get me", "i'll have"]):
        return "order_intent"
    
    elif any(word in message for word in ["complaint", "unhappy", "wrong", "bad", "refund", "angry", "upset"]):
        return "complaint"
    
    elif any(word in message for word in ["recommend", "suggest", "best", "what should", "help me choose"]):
        return "recommendation"
    
    elif any(word in message for word in ["location", "address", "where", "hours", "open", "delivery"]):
        return "location_hours"
    
    elif any(word in message for word in ["hi", "hello", "hey", "good morning"]):
        return "greeting"
    
    else:
        return "general_query"