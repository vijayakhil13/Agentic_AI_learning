import os
from dotenv import load_dotenv
from src.rag_module.vectorstore import FaissVectorStore
from langchain_groq import ChatGroq
load_dotenv()
class RAGSearch:
    def __init__(self,persist_dir:str="faiss_store",embedding_model:str="all-MiniLM-L6-v2",llm_model:str="openai/gpt-oss-120b"):
        self.vectorstore= FaissVectorStore(persist_dir,embedding_model)
        #load or build vectorstore
        faiss_path=os.path.join(persist_dir,"faiss.index")
        meta_path=os.path.join(persist_dir,"metadata.pkl")
        if not (os.path.exists(faiss_path) and os.path.exists(meta_path)):
            from data_loader import load_all_documents
            docs=load_all_documents("data")
            self.vectorstore.build_from_documents(docs)
        else:
            self.vectorstore.load()
        groq_api_key=""
        self.llm=ChatGroq(groq_api_key=groq_api_key,model_name=llm_model)
        print(f"[info] groq llm initialized: {llm_model}")
    def search_and_summarise(self,query:str,top_k:int=5)-> str:
        results=self.vectorstore.query(query,top_k=top_k)
        texts=[r["metadata"].get("text","") for r in results if r["metadata"]]
        context="\n\n".join(texts)
        if not context:
            return "no relevent documents found"
        prompt=f"""summarise the following context for query: '{query}'\n\nContext:\n{context}"""
        response= self.llm.invoke([prompt])
        return response.content