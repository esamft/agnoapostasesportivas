# 🤖 ArbitraTech - Sistema de Arbitragem de Hardware

Sistema inteligente de agentes para identificar oportunidades de arbitragem de hardware/gadgets entre AliExpress e OLX Brasil, com estratégias de marketing integradas para Instagram.

## 📋 O que o projeto faz?

O ArbitraTech utiliza uma arquitetura de múltiplos agentes (baseada em Agno) para:

1. **Scout Agent**: Identifica oportunidades de arbitragem calculando ROI entre preços de compra (AliExpress + taxas) e venda (OLX Brasil)
2. **Marketing Agent**: Cria estratégias de conteúdo e autoridade para venda no Instagram
3. **Maestro**: Orquestra os agentes acima para fornecer uma análise completa

## 🏗️ Arquitetura

```
arbitratech/
├── agents/
│   ├── __init__.py
│   ├── scout.py          # Agente de scouting de preços e ROI
│   └── marketing.py      # Agente de estratégia de marketing
├── tools/                # Ferramentas auxiliares (futuro)
├── data/                 # Dados e cache (futuro)
├── marketing/            # Assets de marketing (futuro)
└── config/               # Configurações (futuro)
```

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone <seu-repositorio>
cd agnoapostasesportivas
```

### 2. Configure o ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install agno openai python-dotenv requests beautifulsoup4 pandas pytrends
```

### 4. Configure sua API Key da OpenAI

Edite o arquivo `.env` e adicione sua chave:

```
OPENAI_API_KEY=sk-sua-chave-aqui
```

## 🎮 Como usar

Execute o sistema:

```bash
python main.py
```

Exemplo de interação:

```
--- 🤖 ArbitraTech Ativado ---
Qual hardware/gadget vamos analisar hoje? Webcam Logitech C920

[O Maestro vai coordenar:]
1. Scout Agent analisa preços no AliExpress e OLX
2. Calcula ROI considerando taxas de importação
3. Marketing Agent sugere 3 posts para Instagram
4. Retorna análise completa com viabilidade
```

## 🧠 Como funciona a Lógica de Arbitragem?

### Cálculo de ROI

```
ROI = ((Preço_Venda - Preço_Compra) / Preço_Compra) * 100
```

**Exemplo:**
- Compra (AliExpress + Remessa Conforme): R$ 250
- Venda (OLX): R$ 400
- ROI = ((400 - 250) / 250) * 100 = **60%**

### Critérios de Sinalização

O Scout Agent só recomenda produtos com:
- ✅ ROI acima de 30%
- ✅ Preço de venda competitivo na OLX
- ✅ Consideração de taxas de importação

## 📊 Componentes do Sistema

### 🔍 Scout Agent
- Pesquisa preços no AliExpress
- Considera taxas da Remessa Conforme
- Compara com preços praticados na OLX
- Calcula ROI automaticamente
- Sinaliza oportunidades > 30% ROI

### 📱 Marketing Agent
- Planeja crescimento orgânico no Instagram
- Cria roteiros mesclando análise técnica + prova de confiança
- Desenvolve guias "Como comprar eletrônicos sem ser enganado"
- Sugere 3 posts por produto analisado

### 🎯 Maestro
- Coordena todos os agentes
- Valida viabilidade financeira via Scout
- Aciona Marketing para estratégia de venda
- Fornece resposta estruturada: Viabilidade + ROI + Plano de Conteúdo

## 🛠️ Tecnologias Utilizadas

- **Agno**: Framework de agentes inteligentes
- **OpenAI GPT-4o**: Modelo de linguagem dos agentes
- **Python 3.x**: Linguagem base
- **python-dotenv**: Gerenciamento de variáveis de ambiente
- **pandas**: Análise de dados (preparado para futuras expansões)
- **pytrends**: Análise de tendências (preparado para futuras expansões)

## 📈 Roadmap Futuro

- [ ] Integração com APIs do AliExpress
- [ ] Scraping automatizado de preços na OLX
- [ ] Dashboard web para visualização
- [ ] Sistema de alertas por Telegram
- [ ] Análise de tendências de mercado com pytrends
- [ ] Gerador automatizado de posts para Instagram
- [ ] Banco de dados para histórico de análises

## ⚠️ Aviso Importante

Este projeto é para fins educacionais e de pesquisa. Sempre verifique:
- Legalidade de importação dos produtos
- Regulamentações da Receita Federal
- Termos de uso das plataformas (AliExpress, OLX, Instagram)
- Garantias e suporte ao consumidor

## 📝 Licença

MIT License

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se livre para:
- Abrir issues
- Sugerir melhorias
- Enviar pull requests

---

Desenvolvido com ❤️ usando Agno Framework
