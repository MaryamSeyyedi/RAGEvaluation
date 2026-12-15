from indexing import vector_store
from langchain.tools import tool


last_retrieved_context = []

@tool
def collecting_info(query: str) -> str:
    """this tool searches the PDF knowledge base and returns the relevant information to the user's question"""
    global last_retrieved_context
    
    relevant_context = vector_store.similarity_search(query, k=2)
    last_retrieved_context = [doc.page_content for doc in relevant_context]
    
    return "\n\n".join(last_retrieved_context)
    