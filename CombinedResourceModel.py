from pydantic import Field, BaseModel
from typing import Literal

class CombinedResourceModel(BaseModel):
    reasoning: str = Field(description="Short step-by-step reasoning for which tool to select next")
    selected_function: Literal["user_select_directory", "embed_directory", "locate_image_indexes", "embed_text", "open_image", "end_tool_selection"] = Field(description="The next tool to execute")
