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

    def index_texts(
        self,
        texts: list[str],
        metadatas: list[dict] = None
    ) -> None:
        """Agrega textos a la base de conocimientos"""
        if not texts:
            return

        ids = [f"doc_{uuid.uuid4().hex[:8]}" for _ in texts]

        if metadatas is None:
            metadatas = [{"fuente": "manual"} for _ in texts]

        self.collection.add(
            ids=ids,
            documents=texts,
            metadatas=metadatas
        )

        print(f"{len(texts)} fragmentos indexados"
              f"Total en DB: {self.collection.count()}")

    def index_chunks(
        self,
        long_text: str,
        chunk_size: int = 500,
        overlap: int = 50,
        base_metadata: dict = None
    ) -> int:
        """Divide un texto largo en chunks"""

        chunk_chars_size = chunk_size * 4

        chunks = []
        start = 0

        while start < len(long_text):
            end = start + chunk_chars_size
            chunk = long_text[start:end]

            if chunk.strip():
                chunks.append(chunk)

            start = end - (overlap*4)

        metadatas = []

        for i, _ in enumerate(chunks):
            meta = (base_metadata or {}).copy()
            meta["chunk_numero"] = i
            meta["chunk_total"] = len(chunks)
            metadatas.append(meta)
        self.index_texts(chunks, metadatas)

        return len(chunks)
