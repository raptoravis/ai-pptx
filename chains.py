from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from schemas import PresentationOutline, SlideContent
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    api_key=os.getenv("ANTIGRAVITY_API_KEY"),
    base_url=os.getenv("ANTIGRAVITY_BASE_URL"),
    model=os.getenv("ANTIGRAVITY_MODEL")
)

# Outline Generation Chain
outline_parser = PydanticOutputParser(pydantic_object=PresentationOutline)

outline_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert presentation planner. Create a structured outline for a presentation based on the given topic."),
    ("user", "Topic: {topic}\n\n{format_instructions}")
])

outline_chain = outline_prompt | llm | outline_parser

# Content Generation Chain
content_parser = PydanticOutputParser(pydantic_object=SlideContent)

content_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert presentation content creator. Generate detailed content for a slide based on the title and presentation context."),
    ("user", "Presentation Title: {presentation_title}\nSlide Title: {slide_title}\n\nProvide 3-5 bullet points and brief speaker notes.\n\n{format_instructions}")
])

content_chain = content_prompt | llm | content_parser

__all__ = ["outline_chain", "content_chain", "outline_parser", "content_parser"]
