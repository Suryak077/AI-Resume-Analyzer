import google.generativeai as genai

genai.configure(
    api_key="YOUR_API_KEY"
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

response = model.generate_content(
    f"""
    Extract technical skills from:

    {resume_text}
    """
)

skills = response.text