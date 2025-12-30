from pptx import Presentation
from pptx.util import Inches, Pt
from schemas import SlideContent, PresentationOutline
import os

def create_presentation(outline: PresentationOutline, slides_content: list[SlideContent], output_file: str = "output.pptx") -> str:
    prs = Presentation()

    # Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]

    title.text = outline.title
    subtitle.text = f"Topic: {outline.topic}"

    # Content Slides
    bullet_slide_layout = prs.slide_layouts[1]

    for content in slides_content:
        slide = prs.slides.add_slide(bullet_slide_layout)
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = content.title

        body_shape = shapes.placeholders[1]
        tf = body_shape.text_frame

        if content.bullet_points:
            tf.text = content.bullet_points[0]
            for point in content.bullet_points[1:]:
                p = tf.add_paragraph()
                p.text = point
        
        if content.speaker_notes:
            notes_slide = slide.notes_slide
            text_frame = notes_slide.notes_text_frame
            text_frame.text = content.speaker_notes

    prs.save(output_file)
    return os.path.abspath(output_file)
