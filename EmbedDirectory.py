import io
import base64
import numpy as np

from ClaudeImageSummarize import summarize_image
from EmbedText import embed_text
from pathlib import Path
from PIL import Image

def embed_directory(directory: str) -> list[dict] | None:
    
    extensions = [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"]
    
    images = []
    
    image_embeddings = []
    
    for item in Path(directory).iterdir():
    
        if item.suffix in extensions:
            
            images.append({"path": str(item),"name": str(item.name), "suffix": item.suffix})

    for image in images:

        print(f"Embedding image {image["name"]}...")
        curr_image = Image.open(image["path"])
        byte_path = io.BytesIO()
        curr_image.save(byte_path, format=image["suffix"].lstrip("."))
        image_encode = base64.b64encode(byte_path.getvalue()).decode("utf-8")
        
        image_summary = summarize_image(image_encode, image["suffix"].lstrip("."))
        
        image_embed_summary = embed_text(image_summary)
        
        print("image embedded successfully\n")
        
        image["summary_embed"] = image_embed_summary
        
        image_embeddings.append(image)
        
    embeddings = [embeds["summary_embed"].flatten() for embeds in image_embeddings]

    x = np.array(embeddings)

    return image_embeddings, x