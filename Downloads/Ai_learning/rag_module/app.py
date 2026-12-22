from src.rag_module.data_loader import load_all_documents
from src.rag_module.embedding import EmbeddingPipeline
from src.rag_module.vectorstore import FaissVectorStore
from src.rag_module.search import RAGSearch
## example usuage
if __name__=="__main__":
    docs=load_all_documents("data")
    #chunks= EmbeddingPipeline().chunks_documents(docs)
    #chunks_vectos=EmbeddingPipeline().embed_chunks(chunks)
    store=FaissVectorStore("faiss_store")
    #store.build_from_documents(docs)
    #store.load()
    #print(store.query("what's is argocd in devops engineer",top_k=3))
    rag_search=RAGSearch()
    query="what is devops engineer key skills required for adding in resume"
    summary= rag_search.search_and_summarise(query,top_k=3)
    print("summarise:",summary)

