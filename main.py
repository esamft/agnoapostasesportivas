import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from arbitratech.agents.scout import scout_agent
from arbitratech.agents.marketing import marketing_agent

load_dotenv()

# Maestro: O Cérebro da Operação
maestro = Agent(
    team=[scout_agent, marketing_agent],
    name="Maestro ArbitraTech",
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "Coordene o Scout para validar a viabilidade financeira do produto.",
        "Acione o Marketing para criar a estratégia de venda e autoridade.",
        "Sempre forneça uma resposta estruturada com: Viabilidade, ROI e Plano de Conteúdo."
    ],
    markdown=True,
    show_tool_calls=True
)

if __name__ == "__main__":
    print("--- 🤖 ArbitraTech Ativado ---")
    produto = input("Qual hardware/gadget vamos analisar hoje? ")
    maestro.print_response(f"Analise o produto: {produto}. Considere revenda na OLX e plano de marketing para Instagram.")
