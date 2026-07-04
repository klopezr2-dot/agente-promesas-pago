def classify_intent(message: str) -> str:
    """
    Clasifica la intención del mensaje del cliente.
    """
    prompt = f"""Clasifica el siguiente mensaje de un cliente de cobranza en UNA SOLA categoría.

Categorías posibles:
- acuerdo: Acepta o propone una fecha de pago concreta.
- reclamo: Queja sobre el servicio, cargos indebidos o errores.
- insulto: Lenguaje ofensivo, groserías o agresiones verbales.
- duda: Pregunta sobre la deuda, montos o condiciones.
- negociacion: Intenta negociar plazos, montos o condiciones.
- despedida: Se despide o quiere terminar la conversación.
- otro: Ninguna de las anteriores.

Mensaje del cliente: "{message}"

Categoría (responde SOLO con la palabra, sin explicación):"""

    try:
        from agent.ollama_client import chat
        response = chat(
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )
        return response.strip().lower()
    except:
        return "otro"