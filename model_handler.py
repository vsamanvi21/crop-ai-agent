import json
import os
from io import BytesIO
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image

load_dotenv(override=True)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

PROMPT = """
You are an expert agricultural pathologist AI. Analyze the provided plant leaf image.
Return ONLY a valid JSON object with these exact keys:
{
  "plant_name": "Identified crop/plant name",
  "status": "Healthy or Diseased or Invalid",
  "confidence": "High or Medium or Low",
  "disease_name": "Exact disease name or None",
  "symptoms": ["symptom 1", "symptom 2"],
  "causes": ["cause 1", "cause 2"],
  "remedies": ["remedy 1", "remedy 2"],
  "preventive_measures": ["measure 1", "measure 2"],
  "farmer_recommendations": ["advice 1", "advice 2"]
}
"""

def analyze_leaf_image(image_bytes: bytes) -> dict:
    image = Image.open(BytesIO(image_bytes))
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[PROMPT, image],
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)