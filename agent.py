from vertexai.agent_engines import LangchainAgent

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

def langgraph_builder(model, *, system_instruction, tools, **kwargs):
    """
    Construtor que define a lógica do agente usando LangGraph.
    As importações devem estar dentro da função para correta serialização no Vertex AI.
    """
    from langchain.agents import create_agent
    
    agent_graph = create_agent(
        model, 
        tools=tools, 
        system_prompt=system_instruction
    )
    return agent_graph

agent = LangchainAgent(
    model="gemini-2.5-flash",
    system_instruction=sell_instructions,
    tools=[save_lead_data],
    runnable_builder=langgraph_builder
)
