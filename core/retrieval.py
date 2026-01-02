from typing import List
import numpy as np
from langchain_core.documents import Document
from sentence_transformers import CrossEncoder

from config import config
from core.vector_store import knowledge_base

# Initialize reranker lazily or globally
_reranker = None

def get_reranker():
    global _reranker
    if _reranker is None:
        print("Initializing CrossEncoder reranker...")
        _reranker = CrossEncoder(config["reranker_model"])
        print("Cross-Encoder ready.")
    return _reranker

def vector_search_only(query: str, section_filter: str = None, k: int = 10) -> List[Document]:
    if knowledge_base.vector_store is None:
        raise ValueError("KnowledgeBase not initialized. Run main setup first.")
        
    filter_dict = {"section": section_filter} if section_filter and "Unknown" not in section_filter else None
    return knowledge_base.vector_store.similarity_search(query, k=k, filter=filter_dict)

def bm25_search_only(query: str, k: int = 10) -> List[Document]:
    if knowledge_base.bm25 is None:
         raise ValueError("KnowledgeBase not initialized.")
         
    tokenized_query = query.split(" ")
    bm25_scores = knowledge_base.bm25.get_scores(tokenized_query)
    top_k_indices = np.argsort(bm25_scores)[::-1][:k]
    return [knowledge_base.doc_map[knowledge_base.doc_ids[i]] for i in top_k_indices]

def hybrid_search(query: str, section_filter: str = None, k: int = 10) -> List[Document]:
    # 1. Keyword Search (BM25)
    bm25_docs = bm25_search_only(query, k=k)

    # 2. Semantic Search (with metadata filtering)
    semantic_docs = vector_search_only(query, section_filter=section_filter, k=k)

    # 3. Reciprocal Rank Fusion (RRF)
    # Deduplicate docs for RRF? 
    # Logic from notebook:
    all_docs = {doc.metadata["id"]: doc for doc in bm25_docs + semantic_docs}.values()
    ranked_lists = [[doc.metadata["id"] for doc in bm25_docs], [doc.metadata["id"] for doc in semantic_docs]]
    
    rrf_scores = {}
    for doc_list in ranked_lists:
        for i, doc_id in enumerate(doc_list):
            if doc_id not in rrf_scores:
                rrf_scores[doc_id] = 0
            rrf_scores[doc_id] += 1 / (i + 61) # RRF rank constant k = 60

    sorted_doc_ids = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)
    final_docs = [knowledge_base.doc_map[doc_id] for doc_id in sorted_doc_ids[:k]]
    return final_docs

def rerank_documents_function(query: str, documents: List[Document]) -> List[Document]:
    if not documents: return []
    reranker = get_reranker()
    pairs = [(query, doc.page_content) for doc in documents]
    scores = reranker.predict(pairs)
    
    # Combine documents with their scores and sort
    doc_scores = list(zip(documents, scores))
    doc_scores.sort(key=lambda x: x[1], reverse=True)
    
    # Return top N documents
    reranked_docs = [doc for doc, score in doc_scores[:config["top_n_rerank"]]]
    return reranked_docs
