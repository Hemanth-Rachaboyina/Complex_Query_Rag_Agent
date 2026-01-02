from typing import List
from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain.docstore.document import Document
from langchain_core.documents import Document

# Initialize globally or lazily
_web_search_tool = None

def get_web_search_tool():
    global _web_search_tool
    if _web_search_tool is None:
        _web_search_tool = TavilySearchResults(k=3)
    return _web_search_tool

def web_search_function(query: str) -> List[Document]:
    tool = get_web_search_tool()
    results = tool.invoke({"query": query})
    # Tavily returns list of dicts with 'url', 'content'
    return [Document(page_content=res["content"], metadata={"source": res["url"]}) for res in results]
