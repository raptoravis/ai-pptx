from typing import TypedDict, Annotated, List
from langgraph.graph import StateGraph, END
from schemas import AgentState, SlideContent
from chains import outline_chain, content_chain, outline_parser, content_parser
from ppt_utils import create_presentation

def plan_outline(state: AgentState):
    print(f"Planning outline for topic: {state.topic}")
    outline = outline_chain.invoke({
        "topic": state.topic,
        "format_instructions": outline_parser.get_format_instructions() 
    })
    return {"outline": outline}

def generate_content(state: AgentState):
    print("Generating slide content...")
    slides_content = []
    outline = state.outline
    
    # Simple sequential generation. Could be parallelized with map-reduce in a real app.
    for slide_title in outline.slides:
        print(f" - Generating: {slide_title}")
        content = content_chain.invoke({
            "presentation_title": outline.title,
            "slide_title": slide_title,
            "format_instructions": content_parser.get_format_instructions()
        })
        slides_content.append(content)
        
    return {"slides_content": slides_content}

def create_pptx(state: AgentState):
    print("Creating PPTX file...")
    path = create_presentation(state.outline, state.slides_content)
    return {"pptx_file_path": path}

# Define Graph
workflow = StateGraph(AgentState)

workflow.add_node("planner", plan_outline)
workflow.add_node("generator", generate_content)
workflow.add_node("creator", create_pptx)

workflow.set_entry_point("planner")
workflow.add_edge("planner", "generator")
workflow.add_edge("generator", "creator")
workflow.add_edge("creator", END)

app = workflow.compile()
