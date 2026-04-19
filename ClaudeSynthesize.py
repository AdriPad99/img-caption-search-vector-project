import anthropic
import instructor
import os

from dotenv import load_dotenv
from SythesizerResourceModel import SynthesizerResourceModel

load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")

claude = instructor.from_anthropic(anthropic.Anthropic(api_key=api_key))

def synthesize_chat(chat_history: list[dict]):
    
    prompt = f"""
    I am going to provide you with a chat history between a user and an LLM and I want you to summarize in in an easy to read user-friendly format for the user.
    
    <chat_history>
        {chat_history}
    </chat_history>
    """
    
    MAX_TOKENS=1096
    MODEL="claude-haiku-4-5-20251001"
    MESSAGES=[
        {
            "role": "user",
            "content": prompt
        }
    ]
    
    response = claude.messages.create(
        max_tokens=MAX_TOKENS,
        model=MODEL,
        messages=MESSAGES,
        response_model=SynthesizerResourceModel
    )
    
    return response