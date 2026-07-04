from textblob import TextBlob

def analyze_sentiment(text: str) -> str:
    try:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity

        if polarity > 0.2:
            return "Positivo 😊"
        elif polarity < -0.2:
            return "Negativo 😟"
        else:
            return "Neutral 😐"
    except:
        return "Neutral 😐"

def analyze_conversation_sentiment(messages: list) -> dict:
    client_messages = [m['content'] for m in messages if m['role'] == 'user']
    full_text = " ".join(client_messages)
    sentiment = analyze_sentiment(full_text)

    return {
        "sentimiento_general": sentiment,
        "total_mensajes_cliente": len(client_messages)
    }