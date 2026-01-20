from pydantic import BaseModel, Field
from typing import List, Optional, Literal

class Review(BaseModel):
    key_themes: List[str] = Field(description="Key themes discussed in the review")
    summary: str = Field(description="Short summary of the review")
    sentiment: Literal["pos", "neg"] = Field(description="Overall sentiment")
    pros: Optional[List[str]] = Field(default=None)
    cons: Optional[List[str]] = Field(default=None)
    name: Optional[str] = Field(default=None)
