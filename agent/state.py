from typing import List, Dict, Optional

class ConversationState:
    def __init__(self, client: dict):
        self.client = client
        self.messages: List[Dict[str, str]] = []
        self.step: int = 0
        self.agreement_reached: bool = False
        self.agreement_date: Optional[str] = None
        self.no_agreement: bool = False

    def add_user_message(self, msg: str):
        self.messages.append({"role": "user", "content": msg})

    def add_assistant_message(self, msg: str):
        self.messages.append({"role": "assistant", "content": msg})

    def get_history_string(self) -> str:
        history = ""
        for msg in self.messages:
            role = "Cliente" if msg["role"] == "user" else "Agente"
            history += f"{role}: {msg['content']}\n"
        return history

    def get_conversation_text(self) -> str:
        return " ".join([msg["content"] for msg in self.messages])

    def is_finished(self) -> bool:
        return self.agreement_reached or self.no_agreement