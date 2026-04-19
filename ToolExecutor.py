import numpy as np

from SelectDirectory import user_select_directory
from EmbedDirectory import embed_directory
from LocateImageIndex import locate_image_indexes
from EmbedText import embed_text
from OpenImage import open_image

def execute_tool(function_requested: str,
                user_directory: str | None = None,
                image_embeds: np.ndarray | None = None,
                image_metadata: list[dict] | None = None,
                image_indexes: np.ndarray | None = None,
                user_query_embed: np.ndarray | None = None,
                summary: str | None = None
                ) -> str | dict | list[dict] | np.ndarray | None:
    
    if function_requested == "user_select_directory":
        
        print(f"executing function user_select_directory...")
        
        directory = user_select_directory()
        
        return directory
    
    elif function_requested == "embed_directory":
        
        print(f"executing function embed_directory...")
        
        user_embed_directory = embed_directory(user_directory)
        
        return user_embed_directory
    
    elif function_requested == "locate_image_indexes":
        
        print(f"executing function locate_image_indexes...")
        
        image_indexes = locate_image_indexes(image_embeds, user_query_embed)
        
        return image_indexes
    
    elif function_requested == "embed_text":
        
        print(f"executing function embed_text...")
        
        embedded_text = embed_text(summary)
        
        return embedded_text
    
    elif function_requested == "open_image":

        print(f"executing function open_image...")

        best_index = image_indexes[0]
        image_path = image_metadata[best_index]["path"]
        open_image(image_path)