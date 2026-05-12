# ✈️ Travel Lead Qualifier Agent

Bem-vindo ao **Travel Lead Qualifier Agent**, um assistente inteligente desenvolvido para a agência de viagens **"Destinos Incríveis"**. Este agente utiliza Inteligência Artificial de ponta para interagir com potenciais clientes, qualificar seus interesses e coletar informações essenciais para o planejamento de viagens.

Este projeto funciona como um laboratório prático para a exploração de arquiteturas de agentes inteligentes. O objetivo central é absorver e consolidar conceitos avançados, como a orquestração de Large Language Models (LLMs), a integração de ferramentas dinâmicas (tool calling) e a gestão de estado em diálogos complexos, aplicando-os em um cenário de negócio real de qualificação de leads.

## 🌟 Funcionalidades

- **Qualificação Conversacional**: O agente interage de forma amigável e natural, evitando formulários estáticos.
- **Extração de Dados Críticos**: Coleta automaticamente:
  - Nome do cliente
  - Destino de interesse
  - Orçamento aproximado
  - Data pretendida para a viagem
- **Integração com Ferramentas**: Utiliza a ferramenta `save_lead_data` para persistir as informações assim que o lead é qualificado.
- **Memória de Sessão**: Mantém o contexto da conversa durante a interação.

## 🛠️ Tecnologias Utilizadas

- **[LangChain](https://www.langchain.com/)**: Framework para orquestração de agentes de IA.
- **[Google Vertex AI](https://cloud.google.com/vertex-ai)**: Plataforma de IA para execução do modelo **Gemini 2.5 Flash**.
- **[UV](https://docs.astral.sh/uv/)**: Gerenciador de pacotes e ambientes Python extremamente rápido.
- **Python 3.14+**: Linguagem base do projeto.

## 🚀 Como Executar

### Pré-requisitos

1. Certifique-se de ter o [UV](https://docs.astral.sh/uv/) instalado. (Sugestão: No macOS, Linux ou WSL, você pode instalar via Homebrew com `brew install uv`).
2. Configure suas credenciais do Google Cloud Vertex AI em seu ambiente.

### Instalação

Clone o repositório e instale as dependências:

```bash
# Sincronizar o ambiente e instalar dependências
uv sync
```

### Execução

Para iniciar o chat interativo com o agente, execute:

```bash
uv run main.py
```

## 📁 Estrutura do Projeto

- `agent.py`: Definição central do agente, instruções de sistema e configuração do `LangchainAgent`.
- `main.py`: Loop de interface de linha de comando (CLI) para interação com o usuário.
- `tools.py`: Implementação das ferramentas (tools) que o agente pode utilizar.
- `utils.py`: Funções auxiliares para tratamento de dados e formatação.
- `pyproject.toml`: Configurações de dependências e metadados do projeto.

## 📝 Instruções do Agente

O agente é instruído a agir como um recepcionista atencioso. Ele não solicita todas as informações de uma vez, garantindo uma experiência de usuário fluida e engajadora. Apenas após obter todos os dados necessários (nome, destino, orçamento e data), ele aciona a função de salvamento.

---
