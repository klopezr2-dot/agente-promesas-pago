import gradio as gr
from agent.state import ConversationState
from agent.negotiator import build_negotiation_prompt
from agent.ollama_client import chat
from agent.tools.date_extractor import extract_date
from agent.tools.sentiment import analyze_sentiment

CLIENTE_PRUEBA = {
    'cliente': 'Juan Perez',
    'deuda': 45.2,
    'dias_mora': 15,
    'canal': 'WhatsApp'
}

def process_message(message, state):
    if state.is_finished():
        return "La conversación ha terminado. Recarga la página.", state

    state.add_user_message(message)

    if state.step == 0:
        state.step = 1
        greeting = f"👋 ¡Hola {state.client['cliente']}! Soy un asistente virtual. Veo que tienes una deuda de ${state.client['deuda']:.2f} con {state.client['dias_mora']} días de mora. ¿Podemos acordar un pago? 🤝"
        state.add_assistant_message(greeting)
        return greeting, state

    prompt = build_negotiation_prompt(state.client)
    messages = [{"role": "user", "content": prompt}]
    messages.extend(state.messages)

    response = chat(messages)
    state.add_assistant_message(response)

    if "ACUERDO_ALCANZADO:" in response:
        date_str = response.split("ACUERDO_ALCANZADO:")[1].strip().rstrip('.')
        fecha = extract_date(date_str)
        if fecha:
            state.agreement_reached = True
            state.agreement_date = fecha
            sentimiento = analyze_sentiment(state.get_conversation_text())
            return f"✅ ¡ACUERDO REGISTRADO!\n\n📋 Cliente: {state.client['cliente']}\n💰 Deuda: ${state.client['deuda']:.2f}\n📅 Fecha: {fecha}\n😊 Sentimiento: {sentimiento}", state

    if "NO_ACUERDO" in response:
        state.no_agreement = True
        return "Lamento que no hayamos llegado a un acuerdo. 👋", state

    return response, state


with gr.Blocks(title="Agente de Promesas de Pago") as demo:
    gr.Markdown("# 🤖 Agente Inteligente de Promesas de Pago")
    
    state = gr.State(ConversationState(CLIENTE_PRUEBA))
    chatbot = gr.Chatbot(label="Conversación", height=400)
    msg = gr.Textbox(label="Escribe tu mensaje", placeholder="Escribe aquí...")
    clear = gr.ClearButton([msg, chatbot], value="Nueva conversación")

    def respond(message, chat_history, state):
        if not message.strip():
            return "", chat_history, state
        
        bot_msg, state = process_message(message, state)
        
        # Formato para Gradio 6.x: lista de diccionarios
        new_history = []
        for item in chat_history:
            if isinstance(item, dict):
                new_history.append(item)
            elif isinstance(item, (tuple, list)) and len(item) == 2:
                new_history.append({"role": "user", "content": item[0]})
                new_history.append({"role": "assistant", "content": item[1]})
        
        new_history.append({"role": "user", "content": message})
        new_history.append({"role": "assistant", "content": bot_msg})
        
        return "", new_history, state

    msg.submit(respond, [msg, chatbot, state], [msg, chatbot, state])

if __name__ == "__main__":
    print("=" * 50)
    print("🤖 AGENTE DE PROMESAS DE PAGO")
    print("=" * 50)
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False)