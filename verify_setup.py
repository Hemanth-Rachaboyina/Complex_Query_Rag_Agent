try:
    import langchain
    import langgraph
    import chromadb
    import bs4
    import rank_bm25
    import requests
    import sentence_transformers
    import tavily
    print("All critical imports successful.")
except ImportError as e:
    print(f"ImportError: {e}")
