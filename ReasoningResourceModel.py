from pydantic import Field, BaseModel

class ReasoningResourceModel(BaseModel):
    
    """Layout of how the LLM should respond with its reasoning"""
    
    reasoning:str = Field(description="Short step-by-step solution to solving user query")