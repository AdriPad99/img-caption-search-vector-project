import anthropic
import os
import instructor

from dotenv import load_dotenv
from ImageSummaryResponseModel import ImageSummaryResponseModel

load_dotenv()
anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

claude = instructor.from_anthropic(anthropic.Anthropic(api_key=anthropic_api_key), mode=instructor.Mode.ANTHROPIC_REASONING_TOOLS)

def summarize_image(image_bytes: str, suffix: str) -> str:
    
    MAX_TOKENS = 1096
    MODEL = "claude-sonnet-5-6"
    MESSAGES = [
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": f"image/{suffix}",
                        "data": image_bytes
                    }
                },
                {
                    "type": "text",
                    "text": """I am sending you an image provided by a user. I want you to summarize the image they provided in a way that would be good for semantic searching"""
                }
            ]
        }
    ]
    
    response = claude.messages.create(
        max_tokens=MAX_TOKENS,
        model=MODEL,
        messages=MESSAGES,
        response_model=ImageSummaryResponseModel
    )
    
    return response.description