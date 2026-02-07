from agno.agent import Agent
from agno.models.openai import OpenAIChat

scout_agent = Agent(
    name="Market Scout",
    role="Especialista em Arbitragem de Hardware",
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "Pesquisar preços no AliExpress considerando taxas (Remessa Conforme).",
        "Comparar com preços médios praticados na OLX Brasil.",
        "Calcular ROI: ((Venda - Compra) / Compra) * 100.",
        "Sinalizar oportunidades com ROI acima de 30%."
    ],
    markdown=True
)
