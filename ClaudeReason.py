import anthropic
import instructor
import os

from dotenv import load_dotenv
from ConvertToolToXml import TOOLS_XML
from CombinedResourceModel import CombinedResourceModel

load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")

claude = instructor.from_anthropic(anthropic.Anthropic(api_key=api_key))

_SYSTEM = [
    {
        "type": "text",
        "text": (
            "You are a reasoning tool selector. Given a user query and chat history, "
            "reason briefly about which tool to call next, then select it.\n\n"
            f"<tools>\n{TOOLS_XML}</tools>"
        ),
        "cache_control": {"type": "ephemeral"},
    }
]

def claude_reasoning(user_input: str, chat_history: list[dict]) -> CombinedResourceModel:
    history_str = "\n".join(str(entry) for entry in chat_history) if chat_history else "None"

    response = claude.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        system=_SYSTEM,
        messages=[
            {
                "role": "user",
                "content": f"<user_query>{user_input}</user_query>\n\n<chat_history>{history_str}</chat_history>",
            }
        ],
        response_model=CombinedResourceModel,
    )

    print(response.reasoning)
    return response
