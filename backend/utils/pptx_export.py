from pptx import Presentation
from pptx.util import Inches
import json

def create_pptx(content: str, file_path: str):
    prs = Presentation()
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    title.text = "Generated Presentation"

    # Assuming content is JSON string with slides
    try:
        slides_data = json.loads(content)
        for slide_data in slides_data:
            slide_layout = prs.slide_layouts[1]  # Title and Content
            slide = prs.slides.add_slide(slide_layout)
            title_shape = slide.shapes.title
            title_shape.text = slide_data.get('title', 'Slide')
            body_shape = slide.placeholders[1]
            body_shape.text = slide_data.get('content', '')
    except json.JSONDecodeError:
        # If not JSON, create single slide
        slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(slide_layout)
        title_shape = slide.shapes.title
        title_shape.text = "Content"
        body_shape = slide.placeholders[1]
        body_shape.text = content

    prs.save(file_path)
