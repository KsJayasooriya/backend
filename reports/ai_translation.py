import os
from google import genai
from google.genai import types

def translate_report(subject, description, target_language):
    """
    Translates the given subject and description of a report using Google Gemini.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return {"error": "GEMINI_API_KEY environment variable not set. Please set it to use translation."}

    client = genai.Client(api_key=api_key)
    
    prompt = f"""
    You are professional translator API. Please translate the following report into {target_language}.
    
    Subject: {subject}
    Description: {description}
    
    Rules:
    - Respond ONLY with the translation in JSON format, no markdown wrapping, no extra text.
    - The JSON should have exactly two keys: "translated_subject" and "translated_description".
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        
        # We need to strip out any potential markdown blocks the model might try to return
        raw_text = response.text.strip()
        if raw_text.startswith("```json"):
            raw_text = raw_text[7:]
        if raw_text.startswith("```"):
            raw_text = raw_text[3:]
        if raw_text.endswith("```"):
            raw_text = raw_text[:-3]

        import json
        return json.loads(raw_text.strip())
        
    except Exception as e:
        return {"error": f"AI translation failed: {str(e)}"}
