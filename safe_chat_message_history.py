from langchain_core.messages import BaseMessage, AIMessage
from langchain_community.chat_message_histories import ChatMessageHistory

from utils import agent_output_to_str


class SafeChatMessageHistory(ChatMessageHistory):
    def add_message(self, message) -> None:
        if not isinstance(message, BaseMessage):
            if isinstance(message, dict):
                message = AIMessage(content=[message])
        super().add_message(message)
