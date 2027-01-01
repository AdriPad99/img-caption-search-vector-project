import anthropic
import instructor
import os

from dotenv import load_dotenv
from ToolResourceModel import ToolResourceModel
from ConvertToolToXml import convert_tools_to_xml

load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")

claude = instructor.from_anthropic(anthropic.Anthropic(api_key=api_key), mode=instructor.Mode.ANTHROPIC_REASONING_TOOLS)

def claude_decide_tool(user_query: str, chat_history: list[dict]) -> dict:
    
    tools = convert_tools_to_xml()
    
    if not chat_history:
    
        prompt = f"""
        You are a tool picker. Select the single best tool for the user query. Output only the tool selection with no preamble or explanation.

        <user_query>
            {user_query}
        </user_query>

        <tools>
            {tools}
        </tools>
        """
        
        MAX_TOKENS=4096
        MODEL="claude-sonnet-5-6"
        MESSAGES=[
            {
                "role": "user",
                "content": prompt
            }
        ]

        response = claude.messages.create(
            response_model=ToolResourceModel,
            max_tokens=MAX_TOKENS,
            model=MODEL,
            messages=MESSAGES,
        )

        print(response.selected_function)

        return response

    history_str = "\n".join(str(entry) for entry in chat_history)

    prompt = f"""
        You are a tool picker. Select the single best next tool for the scenario. Output only the tool selection with no preamble or explanation.

        <user_query>
            {user_query}
        </user_query>

        <chat_history>
            {history_str}
        </chat_history>

        <tools>
            {tools}
        </tools>
        """

    MAX_TOKENS=4096
    MODEL="claude-sonnet-5-6"
    MESSAGES=[
        {
            "role": "user",
            "content": prompt
        }
    ]
    
    response = claude.messages.create(
        response_model=ToolResourceModel,
        max_tokens=MAX_TOKENS,
        model=MODEL,
        messages=MESSAGES,
    )
    
    print(response.selected_function)
    
    
    return response