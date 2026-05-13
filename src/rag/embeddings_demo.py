from http import client
import os
import math
from urllib import response
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()


def get_embedding(text: str) -> list[float]:
    """Convierte texto a vector 1536 dimensiones."""
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text,
    )

    return response.data[0].embedding


def cosine_similarity(vector_a: list[float], vector_b: list[float]) -> float:
    """Calcula que tan similares son dos vectores"""

    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))

    magnitude_a = math.sqrt(sum(a ** 2 for a in vector_a))
    magnitude_b = math.sqrt(sum(b ** 2 for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


if __name__ == "__main__":
    print("="*60)
    print("Embeddings: Busqueda por vector")
    print("="*60)

    embedding_vector = get_embedding("Hombre")
    embedding_vector_b = get_embedding("Mujer")

    similarity = cosine_similarity(embedding_vector, embedding_vector_b)

    print(similarity)
