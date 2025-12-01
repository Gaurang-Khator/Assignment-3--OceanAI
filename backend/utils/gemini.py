import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_content(prompt: str) -> str:
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content(prompt)
    return response.text

def refine_content(original_content: str, refinement_instructions: str) -> str:
    prompt = f"Original content:\n{original_content}\n\nRefinement instructions: {refinement_instructions}\n\nPlease refine the content accordingly."
    return generate_content(prompt)
