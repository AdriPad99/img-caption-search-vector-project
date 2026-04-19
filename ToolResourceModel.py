from pydantic import Field, BaseModel
from typing import Literal

class ToolResourceModel(BaseModel):
    
    """Format of how the LLM should generate tool calls"""
    
    selected_function: Literal["user_select_directory", "embed_directory", "locate_image_indexes", "embed_text", "open_image", "end_tool_selection"] = Field(description="Functions that the LLM can choose from to execute")
    directory: str | None = Field(description="The path to the directory that the user selected")
    chat_history: list[dict] | None = Field(description="Full chat history between the user/LLM")