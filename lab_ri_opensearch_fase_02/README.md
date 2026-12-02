# Fase 2: busca semântica, fusão e reranking

Use o ID de equipe já atribuído. Extraia este pacote em pasta separada; a solução léxica da Fase 1 permanece congelada. `data/dev` traz os mesmos 10 mil documentos e 30 consultas públicas da Fase 1. Os 6 documentos e 12 consultas entregues por equipe na entrega 00 compõem o teste agregado reservado à organização.

## Faça nesta ordem

1. Instale Python 3.11/3.12, Docker Compose e `python -m pip install -r requirements-neural.txt`. Os modelos são baixados na primeira execução; reserve tempo, memória e espaço.
2. Execute `docker compose up -d` e `python -m jupyter lab`; verifique o motor em `notebooks/00_Ambiente.ipynb`.
3. Implemente as duas funções de `starter/strategies.py`. A fusão combina rankings léxico e denso; o reranking reordena somente candidatos existentes. Leia as docstrings para assinatura e retorno.
4. Execute `notebooks/03_Fase2_Semantico.ipynb` e compare dense, RRF e reranking na base pública `data/dev`. Faça e identifique pelo menos uma alteração própria na fusão ou no reranking; registre métricas antes e depois, mesmo se piorarem.
5. Salve `comparison.csv` com colunas `experiment,method,change,ndcg@10,recall@100,mrr@10`. Escolha uma configuração final e complete a pasta de entrega criada pelo notebook.

## Entrega: um ZIP por equipe

Nome: `equipe_XX_fase2.zip`. Na raiz: `run.py`, `config.json`, `strategies.py`, `README_EQUIPE.md`, `requirements-extra.txt` (vazio se não usar extras) e `resultados_dev/comparison.csv`. Inclua módulos próprios importados. O README informa ID, integrantes, fórmula da fusão, uso do reranker, alteração própria, comparação, escolha final e comando de reprodução.

Exemplo a partir da raiz do pacote extraído: `python entregas/equipe_XX_phase2_solution/run.py --data data/dev --out resultados/check_fase2 --index ri-equipe_XX-check-fase2`. O comando precisa criar `run.csv` e `run.meta.json` conforme `docs/CONTRATOS_E_METRICAS.md`. Não envie modelos baixados, corpus, ambiente virtual ou solução do Lab 4.

A organização executa o baseline léxico congelado nas mesmas consultas do teste da Fase 2 para calcular o delta de NDCG@10. A planilha de julgamento, se atribuída, chega **já populada** e individualmente após o congelamento. Preencha somente `relevance` e `justificativa`; ela não integra o ZIP da Fase 2.
