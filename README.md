# Simulação de Cenários para Ativos | Protótipo Quantitativo

> **Status:** versão beta demonstrativa  
> **Escopo:** estudo independente com série de preços sintética. Não são utilizados dados de empresas listadas ou cotações reais.

Protótipo para explorar o comportamento de uma série de preços fictícia e construir três trajetórias hipotéticas: conservadora, central e otimista. O objetivo é demonstrar manipulação de séries temporais, cálculo de retornos e análise de cenários em uma estrutura pequena e transparente.

## Objetivo

Apresentar uma forma introdutória de resumir o histórico de um ativo fictício e simular trajetórias futuras com base na média e no desvio-padrão dos retornos diários observados.

## O que esta versão entrega

- Série histórica sintética de um ativo fictício.
- Cálculo de retornos percentuais diários.
- Média móvel de dez observações.
- Estimativa simples da média e volatilidade dos retornos.
- Simulação de três cenários para vinte pregões.
- Exportação dos cenários em CSV e gráfico comparativo.

## Tecnologias

- Python
- Pandas
- NumPy
- Matplotlib

## Estrutura

```text
predicao-valor-acao/
├── data/
│   ├── ativo_sintetico.csv
│   └── README.md
├── docs/
│   └── metodologia.md
├── outputs/
│   └── .gitkeep
├── src/
│   └── main.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Como executar

Requer Python 3.10 ou superior.

```bash
python -m venv .venv
```

Ative o ambiente virtual e instale as dependências:

```bash
pip install -r requirements.txt
python src/main.py
```

O script cria `outputs/cenarios_ativo.csv` e `outputs/cenarios_ativo.png`.

## Metodologia resumida

Os retornos diários são calculados a partir dos preços de fechamento fictícios. A média dos retornos representa a trajetória central; a média menos um desvio-padrão representa o cenário conservador; e a média mais um desvio-padrão representa o cenário otimista. As taxas são aplicadas de forma composta ao último preço disponível.

Essas trajetórias são exercícios determinísticos de sensibilidade, não previsões probabilísticas nem estimativas de preço-alvo.

## Privacidade e origem dos dados

A série foi construída artificialmente para o projeto. Não representa uma ação, companhia, ticker ou período real de negociação.

## Próximos passos

1. Comparar a simulação com modelos alternativos.
2. Incluir janelas móveis para observar mudanças de volatilidade.
3. Avaliar o efeito de choques pontuais na trajetória simulada.
4. Adicionar métricas de risco em uma versão futura.

## Aviso importante

O projeto é educacional. Os cenários não são recomendações de compra ou venda, não constituem aconselhamento financeiro e não devem orientar decisões de investimento.
