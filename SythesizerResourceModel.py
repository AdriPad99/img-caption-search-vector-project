from pydantic import Field, BaseModel

class SynthesizerResourceModel(BaseModel):
    
    summary: str = Field(description="Synthesized summary of the cumulative chat thats in a user-friendly easy to read format")