from pydantic import Field, BaseModel

class ImageSummaryResponseModel(BaseModel):
    
    """Layout of how the LLM should output its response for image summarizations"""
    
    description:str = Field(description="Summary of an image used for semantic purposes")