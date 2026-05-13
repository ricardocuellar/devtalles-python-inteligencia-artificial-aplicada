"""Demo chromadb"""
from PIL.ImageShow import im
import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv
import os

load_dotenv()


def create_chroma_client(persist: bool = True):
    """Crea un cliente de ChromaDB"""
    if persist:
        return chromadb.PersistentClient(path="./data/chromadb")
    else:
        return chromadb.EphemeralClient()


def create_collection(client, name: str):
    """Crear una colección"""
    openai_em = embedding_functions.OpenAIEmbeddingFunction(
        api_key=os.getenv("OPENAI_API_KEY"),
        model_name="text-embedding-3-small"
    )

    collection = client.get_or_create_collection(
        name=name,
        embedding_function=openai_em,
        metadata={"description": "Base de conocimiento del curso"}
    )

    return collection


def add_documents(collection, documents: list[dict]) -> None:
    """Agrega documentos a ChromaDB"""
    collection.add(
        ids=[doc["id"] for doc in documents],
        documents=[doc["texto"] for doc in documents],
        metadatas=[doc["metadata"] for doc in documents],
    )

    print(f"OK {len(documents)} documentos agregados a ChromaDB")


def search_similar(collection, question: str, n_results: int = 3) -> list[dict]:
    """Busca documentos más relevantes"""
    results = collection.query(
        query_texts=[question],
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )

    formatted_docs = []

    for i in range(len(results["documents"][0])):
        formatted_docs.append({
            "texto": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "similitud": round(1-(results["distances"][0][i]), 3)
        })

    return formatted_docs
