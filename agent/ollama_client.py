from agent.config import OLLAMA_HOST, MODEL_NAME
import requests
import json

def chat(messages: list[dict], temperature: float = 0.7) -> str:
    """
    Envía mensajes a Ollama usando la API REST directamente.
    """
    try:
        url = f"{OLLAMA_HOST}/api/chat"
        
        # Limpiar mensajes para asegurar formato correcto
        clean_messages = []
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            clean_messages.append({
                "role": role,
                "content": content
            })
        
        payload = {
            "model": MODEL_NAME,
            "messages": clean_messages,
            "stream": False,
            "options": {
                "temperature": temperature
            }
        }
        
        print(f"📤 Enviando a {url}")
        print(f"   Payload: {json.dumps(payload, indent=2)[:300]}...")
        
        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        
        data = response.json()
        content = data.get("message", {}).get("content", "")
        
        print(f"📥 Respuesta: {content[:100]}...")
        return content
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar a Ollama. ¿Está corriendo?")
        return "Error de conexión. Verifica que Ollama esté ejecutándose."
    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")
        return "Lo siento, ocurrió un error técnico. Intenta de nuevo."