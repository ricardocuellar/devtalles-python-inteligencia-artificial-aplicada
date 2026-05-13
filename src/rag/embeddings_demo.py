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


if __name__ == "__main__":
    print("="*60)
    print("Embeddings: Busqueda por vector")
    print("="*60)

    embedding_vector = get_embedding("Ricardo Cuéllar")
    print(embedding_vector)
