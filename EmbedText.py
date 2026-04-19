import voyageai
import os
import numpy as np

from dotenv import load_dotenv

load_dotenv()
voyage_api_key = os.getenv("VOYAGE_API_KEY")

voyage = voyageai.Client(api_key=voyage_api_key)

def embed_text(summary: str) -> "np.ndarray | None":

    result = voyage.embed(texts=[summary],model="voyage-3")
    x = np.array(result.embeddings[0]).reshape(1, -1)

    return x