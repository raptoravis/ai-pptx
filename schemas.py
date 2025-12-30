from typing import List, Optional
from pydantic import BaseModel, Field

class SlideContent(BaseModel):
    title: str = Field(description="Title of the slide")
    bullet_points: List[str] = Field(description="List of bullet points for the slide")
    speaker_notes: Optional[str] = Field(description="Speaker notes for the slide", default="")

class PresentationOutline(BaseModel):
    title: str = Field(description="Title of the presentation")
    topic: str = Field(description="Topic of the presentation")
    slides: List[str] = Field(description="List of slide titles/topics")

class AgentState(BaseModel):
    topic: str
    outline: Optional[PresentationOutline] = None
    slides_content: List[SlideContent] = Field(default_factory=list)
    pptx_file_path: Optional[str] = None
