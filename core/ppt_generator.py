from pptx import Presentation
import os
from .llm_engine import parse_text_to_structure

def generate_ppt_file(input_text, api_key=None, base_url=None, model_name="gpt-3.5-turbo"):
    data = parse_text_to_structure(input_text, api_key, base_url, model_name)
    prs = Presentation()
    
    # 封面
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = data.get("title", "AI Course")
    
    # 内容页
    for slide_data in data.get("slides", []):
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = slide_data.get("heading", "")
        slide.shapes.placeholders[1].text_frame.text = slide_data.get("content", "")
    
    os.makedirs("output", exist_ok=True)
    path = "output/generated_course.pptx"
    prs.save(path)
    return path