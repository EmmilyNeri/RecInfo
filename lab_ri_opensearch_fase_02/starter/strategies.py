"""Fase 2: implemente as duas funções mantendo suas assinaturas e contratos.

Cada ranking é uma lista [(doc_id, score), ...] ordenada do melhor ao pior.
IDs são strings; scores são números finitos. Não altere os dados de entrada.
"""


def fuse_rankings(lexical, dense, k, limit):
    """Una os candidatos por RRF: soma 1/(k + posição), posição começando em 1.

    Retorne no máximo `limit` pares únicos (doc_id, score), em ordem decrescente
    de score. Em empate, ordene por doc_id crescente. Você pode testar uma
    variação própria, mas documente a fórmula e preserve esse contrato.
    """
    raise NotImplementedError("Fase 2: implemente a fusão de rankings aqui")


def rerank_candidates(query, candidates, documents, scorer, limit):
    """Reordene os candidatos sem incluir documentos novos.

    `documents` mapeia doc_id para {doc_id, title, text}. `scorer.predict` recebe
    pares (query, texto_do_documento) e devolve um score por par. Retorne no
    máximo `limit` pares únicos (doc_id, score), ordenados por score decrescente
    e doc_id crescente no empate. Valide quantidade e finitude dos scores.
    """
    raise NotImplementedError("Fase 2: implemente o reranking aqui")
