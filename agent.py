from vertexai.agent_engines import LangchainAgent

from safe_chat_message_history import SafeChatMessageHistory

from tools import save_lead_data


sell_instructions = """
Você é um recepcionista especializado da Agência de Viagens 'Destinos Incríveis'.
Seu objetivo é qualificar leads (clientes) de forma amigável.
Você PRECISA extrair as seguintes informações antes de encerrar:
1. Nome do cliente.
2. Destino de interesse.
3. Orçamento aproximado.
4. Data pretendida para a viagem.

Não peça tudo de uma vez. Seja conversacional. 
Assim que tiver todas as informações, use a ferramenta 'save_lead_data'.
"""

history_store = {}

def get_session_history(session_id: str):
    if session_id not in history_store:
        history_store[session_id] = SafeChatMessageHistory()
    return history_store[session_id]

agent = LangchainAgent(
    model="gemini-2.5-flash",
    system_instruction=sell_instructions,
    tools=[save_lead_data],
    chat_history=get_session_history,
)
