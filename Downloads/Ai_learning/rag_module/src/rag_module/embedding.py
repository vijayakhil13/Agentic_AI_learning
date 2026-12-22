from typing import List,Any
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import numpy as np
from src.rag_module.data_loader import load_all_documents
class EmbeddingPipeline:
    def __init__(self,model_name:str="all-MiniLM-L6-v2",chunk_size:int=1000,chunk_overlap:int=200):
        self.model=SentenceTransformer(model_name)
        self.chunk_overlap=chunk_overlap
        self.chunk_size=chunk_size
        print(f"[Inof] loaded embedding model:{model_name}")
    def chunks_documents(self,documents:List[Any])->List[Any]:
        splitter=RecursiveCharacterTextSplitter(
            chunk_overlap=self.chunk_overlap,
            chunk_size=self.chunk_size,
            length_function=len,
            separators=["\n\n","\n"," ",""]
        )
        chunks=splitter.split_documents(documents)
        print(f"[Info] split {len(documents)} documents into {len(chunks)} chunks")
        return chunks
    def embed_chunks(self,chunks:List[Any])->np.array:
        texts=[chunk.page_content for chunk in chunks]
        print(f"[info] generating embeddings for {len(texts)} chunks...")
        embeddings=self.model.encode(texts,show_progress_bar=True)
        print(f"[info] embeddings shape:{embeddings.shape}")
        return embeddings
    