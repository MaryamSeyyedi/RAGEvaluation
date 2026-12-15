from dotenv import load_dotenv

from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import OpenAIEmbeddings

from file_reader import extract_paragraphs

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
vector_store = InMemoryVectorStore(embeddings)

chunks = extract_paragraphs(pdf_path="pdfs/Penguins_ACL.pdf")
vector_store.add_texts(texts=chunks)
print(f"{len(chunks)} chunks indexed in the vector store.")
