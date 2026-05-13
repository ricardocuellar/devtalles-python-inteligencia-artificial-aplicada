import os
import chromadb
from chromadb.utils import embedding_functions
from openai import OpenAI
from dotenv import load_dotenv
import uuid


load_dotenv()

openai_client = OpenAI()


class RAGPipeline:
    """Pipeline RAG completo"""

    def __init__(self, collection_name: str, db_path: str = "./data/chromadb"):
        """Inicializando el pipeline con ChromaDB"""
        self.chroma_client = chromadb.PersistentClient(path=db_path)

        self.embedding_fn = embedding_functions.OpenAIEmbeddingFunction(
            api_key=os.getenv("OPENAI_API_KEY"),
            model_name="text-embedding-3-small"

        )

        self.collection = self.chroma_client.get_or_create_collection(
            name=collection_name,
            embedding_function=self.embedding_fn,
        )

        print(f"RAG Pipeline iniciado, Colección: {collection_name}"
              f"Documentos: {self.collection.count()}")
