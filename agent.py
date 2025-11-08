# agent.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables (optional)
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not set!")

# Configure Gemini API
genai.configure(api_key=api_key)
model = genai.GenerativeModel("models/gemini-2.5-flash")

def answer_why_not(query, actual_cat, alt_cat):
    """
    Generate an explanation of why the product fits the actual category instead of the alternative.
    """
    prompt = f"Explain why '{query}' fits better in '{actual_cat}' category instead of '{alt_cat}' in a retail dataset context."
    response = model.generate_content(prompt)
    return response.text
