import json

from google import genai
from app.settings import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)


def analyse_input_with_llm(input: str):

    prompt = f"""
    Return a valid JSON object only.
    Do not use markdown.
    Do not wrap the JSON in backticks.
    Use exactly these keys: sentiment, category, summary
    
    Text: {input}
    """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )

    return json.loads(response.text)