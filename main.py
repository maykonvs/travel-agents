from agent import agent

def main():
    print("--- Bem-vindo à Destinos Incríveis! (Digite 'sair' para encerrar) ---")

    # Para este teste local simples, o agente responderá a cada entrada.
    # Nota: Para persistência real de memória entre turnos, seria necessário 
    # configurar um session_id conforme as fontes [4].
    while True:
        pergunta_usuario = input("\nVocê: ")
        
        if pergunta_usuario.lower() in ["sair", "exit", "quit"]:
            print("Agente: Até logo! Tenha um ótimo dia.")
            break

        try:
            # O agent.query envia o texto e retorna a resposta estruturada [1, 2]
            resposta = agent.query(input=pergunta_usuario)
            
            # Exibe o conteúdo da resposta do agente
            print(f"Agente: {resposta['output']}")
            
        except Exception as e:
            print(f"Erro na consulta: {e}")


if __name__ == "__main__":
    main()
