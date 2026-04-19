import numpy as np

from EmbedText import embed_text
from sklearn.metrics.pairwise import cosine_similarity

def locate_image_indexes(image_embeds: np.ndarray, user_query_embed: np.ndarray) -> list:
    
    similarities = cosine_similarity(image_embeds, user_query_embed).flatten()

    top_images = np.argsort(similarities)[::-1][:3]

    print(top_images)
    
    return top_images