import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
MODEL_NAME = os.getenv("MODEL_NAME", "gemma4:31b-cloud")

print(f"✅ Configuración cargada:")
print(f"   Host: {OLLAMA_HOST}")
print(f"   Modelo: {MODEL_NAME}")