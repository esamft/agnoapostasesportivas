from agno.agent import Agent
from agno.models.openai import OpenAIChat

marketing_agent = Agent(
    name="Marketing & Authority",
    role="Estrategista de Growth e Confiança",
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "Planejar crescimento orgânico no Instagram.",
        "Criar roteiros que misturam análise técnica com prova de confiança.",
        "Desenvolver guias de 'Como comprar eletrônicos sem ser enganado'.",
        "Sugerir 3 posts para cada oportunidade de arbitragem encontrada."
    ],
    markdown=True
)
