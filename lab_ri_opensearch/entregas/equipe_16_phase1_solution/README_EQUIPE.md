# Equipe 16 — Fase 1: Busca léxica com BM25 no OpenSearch

**ID da equipe:** equipe_16

**Integrantes:**

- Tarcisio Araujo de Oliveira (123210061)
- Emmily Neri Araújo Almeida (123210718)
- Maria Clara Augusta Santos (123210361)
- Danilo Henrique Peixoto de Sales (123210295)

**Comando de reprodução** (a partir da raiz do pacote):

```bash
python entregas/equipe_16_phase1_solution/run.py --data data/dev --out resultados/check_fase1 --index ri-equipe_16-check-fase1
```

## 1. Objetivo

Esta fase consistiu em construir e avaliar uma busca léxica com BM25 no OpenSearch 3.9.0, comparando configurações de analyzer e dos parâmetros `k1` e `b`, e escolher uma configuração final para o teste agregado da disciplina.

## 2. Metodologia

Os experimentos usaram o conjunto `data/dev`: 10.000 documentos do WebFAQ em português, 30 consultas e um documento relevante por consulta. Todos os documentos têm título vazio, de modo que a busca ocorre apenas sobre o campo `text`.

A configuração de referência foi o BM25 com parâmetros padrão (`k1 = 1,2`, `b = 0,75`) e analyzer `portuguese`. A partir dela, executamos uma grade de 32 configurações:

- analyzer ∈ {`portuguese`, `standard`};
- `k1` ∈ {0,9; 1,2; 1,6; 2,0};
- `b` ∈ {0,5; 0,75; 0,9; 1,0}.

Em seguida, fizemos um refinamento com três configurações próximas da melhor região encontrada: (`k1` = 0,7; `b` = 0,90), (0,8; 0,95) e (0,9; 0,95). No total, foram avaliadas 35 configurações, listadas em `resultados_dev/comparison.csv`.

O critério principal de comparação foi o NDCG@10, com Recall@100 como desempate e MRR@10 como métrica complementar. Como cada consulta possui um único documento relevante, NDCG@10 e MRR@10 refletem essencialmente a posição desse documento no ranking. Além das médias, comparamos os resultados consulta a consulta, já que, com apenas 30 consultas, a variação de uma única consulta pode alterar a média em até 0,03.

## 3. Resultados

A Tabela 1 reúne as configurações mais relevantes para a análise.

**Tabela 1.** Resultados no conjunto de desenvolvimento.

| Experimento | Analyzer | k1 | b | NDCG@10 | Recall@100 | MRR@10 |
|---|---|---|---|---|---|---|
| sta_k12_b075 | standard | 1,2 | 0,75 | 0,7745 | 0,9667 | 0,7575 |
| sta_k09_b100 | standard | 0,9 | 1,0 | 0,7778 | 0,9667 | 0,7608 |
| por_k12_b075 (referência) | portuguese | 1,2 | 0,75 | 0,8513 | 0,9667 | 0,8256 |
| por_k16_b075 | portuguese | 1,6 | 0,75 | 0,8640 | 0,9667 | 0,8426 |
| por_k07_b090 | portuguese | 0,7 | 0,9 | 0,8539 | 0,9667 | 0,8389 |
| **por_k09_b090 (final)** | **portuguese** | **0,9** | **0,9** | **0,8662** | **0,9667** | **0,8556** |
| por_k09_b095 | portuguese | 0,9 | 0,95 | 0,8662 | 0,9667 | 0,8556 |
| por_k09_b100 | portuguese | 0,9 | 1,0 | 0,8662 | 0,9667 | 0,8556 |
| por_k08_b095 | portuguese | 0,8 | 0,95 | 0,8662 | 0,9667 | 0,8556 |

**Figura 1.** As dez configurações com maior NDCG@10.

![Top 10 configurações por NDCG@10](resultados_dev/top10_ndcg.png)

**Figura 2.** NDCG@10 em função de `k1` e `b`, para cada analyzer.

![NDCG@10 por k1 e b](resultados_dev/heatmap_k1_b.png)

## 4. Discussão

**Analyzer.** A escolha do analyzer foi o fator de maior impacto. Com `portuguese`, o NDCG@10 variou entre 0,82 e 0,87; com `standard`, entre 0,74 e 0,78, e o `portuguese` superou o `standard` em todas as combinações de parâmetros. O analyzer `portuguese` remove stopwords e aplica stemming, o que permite associar variações de uma mesma palavra entre consulta e documento. Alguns casos do conjunto de desenvolvimento ilustram esse efeito:

- na consulta "Quais taxas são cobradas por meio do cartão de crédito?", o documento relevante passou da posição 76 para a 1ª, pois o texto usa "taxa" no singular;
- em "Qual melhor lugar para comprar roupa em São Paulo?", passou da posição 85 para a 1ª ("roupa" e "roupas");
- em "Quantos cartões SIM e como inserir o SIM?", passou de fora do top 100 para a 10ª posição, já que o documento fala em "cartão SIM".

**Parâmetro k1.** Valores menores de `k1` apresentaram melhor desempenho. Com o analyzer `portuguese`, a média do NDCG@10 caiu de 0,861 (`k1` = 0,9) para 0,838 (`k1` = 2,0), e a tendência foi semelhante com `standard`. Como `k1` controla a saturação da frequência dos termos, valores baixos favorecem documentos que contêm mais termos distintos da consulta, em detrimento de documentos que apenas repetem um mesmo termo.

**Parâmetro b.** Com `k1` = 0,9, valores altos de `b` (0,9 e 1,0) produziram o melhor resultado (0,8662). Um `b` maior aumenta a penalização de documentos longos, o que tende a favorecer respostas mais objetivas. Os documentos têm em média 48 palavras, mas alguns ultrapassam mil.

**Região estável.** As configurações (0,9; 0,90), (0,9; 0,95), (0,9; 1,00) e (0,8; 0,95) obtiveram métricas idênticas, pois o documento relevante de cada consulta ficou na mesma posição em todas elas, ainda que a ordem dos demais documentos varie. A redução para `k1` = 0,7 piorou o resultado (0,8539), o que delimita essa região.

**Pico isolado.** A configuração (`k1` = 1,6; `b` = 0,75) atingiu 0,8640, mas suas vizinhas tiveram desempenho bem inferior (`b` = 0,5: 0,833; `b` = 0,9: 0,854; `b` = 1,0: 0,840). Esse comportamento sugere um resultado instável, com pouca chance de se repetir em outros dados.

## 5. Decisão final

A configuração escolhida foi **por_k09_b090**: analyzer `portuguese`, `k1 = 0,9` e `b = 0,9`.

A decisão se apoia em três pontos. Primeiro, o analyzer `portuguese` foi superior em todos os cenários testados. Segundo, entre as configurações empatadas no topo, optamos pelo centro da região estável: `b = 0,9` está entre vizinhos de mesmo desempenho sem chegar ao extremo `b = 1`, e `k1 = 0,9` está afastado de 0,7, onde o desempenho caiu. Terceiro, o teste final será feito sobre outro corpus, com consultas novas e julgamentos graduados (0, 1 e 2), o que favorece uma configuração estável em vez da que obteve o maior valor pontual no conjunto de desenvolvimento.

Na comparação consulta a consulta com a referência (por_k12_b075), a configuração final melhorou 2 consultas, piorou 1 e manteve 27 inalteradas. As melhoras ocorreram em "Quanto custa para fazer um orçamento para desentupimento?" e "O que é um scheduler de mídias sociais?", em que o documento relevante subiu da 2ª para a 1ª posição. A piora ocorreu em "Quantos cartões SIM e como inserir o SIM?", em que o documento relevante caiu da 10ª para a 18ª posição. O ganho médio sobre a referência (+0,015 de NDCG@10) é pequeno e pode não ser significativo, mas não houve perda em nenhuma das métricas médias.

## 6. Dificuldades e limitações

- **Configuração da entrega.** O `config.json` gerado pela célula de entrega do notebook não incluía o campo `opensearch_version`, utilizado pelo `os_retrieval.py` como configuração padrão. Por isso, o `run.py` falhava com `KeyError` ao ser executado a partir da pasta da entrega. O problema foi resolvido com a inclusão de `"opensearch_version": "3.9.0"` no `config.json`, sem alteração nos módulos fornecidos.
- **Escolha dos parâmetros.** Muitas configurações ficaram com valores muito próximos, algumas idênticas, e com apenas 30 consultas diferenças pequenas podem ser ruído. Para não decidir apenas pelo maior valor, usamos as Figuras 1 e 2: a primeira mostra quais configurações estão de fato empatadas no topo, e a segunda evidencia a região estável e os picos isolados.
- **Diferença de vocabulário.** Na consulta "Como se deu a formação histórica dos estados brasileiros?", o documento relevante fala em "criação dos estados do Brasil". Como os termos não coincidem ("formação" e "criação"; "brasileiros" e "Brasil"), a busca léxica não aproxima os dois textos. Com `standard`, o documento aparecia na 17ª posição; com `portuguese`, ficou fora do top 100. É a única consulta não recuperada pela configuração final, e um caso em que uma abordagem semântica tende a ter melhor desempenho.
- **Informação ausente no documento.** A consulta sobre o contato da empresa "A & R Poste Padrao LTDA" contém nome e CNPJ, mas o documento relevante não menciona nenhum dos dois, apenas telefones mascarados. Nenhuma configuração léxica o posicionou no top 10.
- **Limitações da avaliação.** O conjunto de desenvolvimento tem apenas 30 consultas, com um único documento relevante cada. O `judged@10` é baixo (cerca de 9%): a maior parte dos documentos recuperados não possui julgamento e é tratada como não relevante, o que pode subestimar as métricas. O Recall@100 foi de 0,9667 (29 de 30 consultas) em todas as configurações com `portuguese`, ou seja, os ajustes de `k1` e `b` alteraram a posição do documento relevante no ranking, mas não o conjunto de consultas em que ele aparece entre os 100 primeiros.
