import numpy as np
from rank_bm25 import BM25Okapi
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from config import config

class KnowledgeBase:
    def __init__(self):
        self.vector_store = None
        self.bm25 = None
        self.doc_map = {}
        self.doc_ids = []
        self.embedding_function = OpenAIEmbeddings(model=config['embedding_model'])

    def initialize(self, documents):
        if not documents:
            print("Warning: No documents provided to KnowledgeBase initialization.")
            return

        print("Creating advanced vector store with metadata...")
        # Note: In a real persistent app, we might check if DB exists. 
        # For this conversion, we follow notebook logic: create from documents.
        # But Chroma persists to disk by default if persist_directory is set?
        # Notebook didn't specify persist_directory but printed "Vector store created".
        # We will use the config dir for persistence to avoid re-ingesting every run if possible,
        # OR just re-create as per notebook flow for simplicity/correctness first.
        
        # To match notebook exactly (in-memory feel but using Chroma):
        self.vector_store = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_function,
            collection_name="deep_thinking_rag"
            # persist_directory=config["vector_store_dir"] # Optional persistence
        )
        print(f"Advanced vector store created with {self.vector_store._collection.count()} embeddings.")

        print("Building BM25 index for keyword search...")
        self.doc_ids = [doc.metadata["id"] for doc in documents]
        self.doc_map = {doc.metadata["id"]: doc for doc in documents}
        
        tokenized_corpus = [doc.page_content.split(" ") for doc in documents]
        self.bm25 = BM25Okapi(tokenized_corpus)
        print("KnowledgeBase initialized.")

# Global instance
knowledge_base = KnowledgeBase()
