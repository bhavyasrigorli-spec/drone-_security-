
import os
import time
import json
import streamlit as st

from dotenv import load_dotenv
from google import genai

# Load local .env file (used when running on your computer)
load_dotenv()


def get_api_key():
    # First check local environment variables
    api_key = os.getenv("GEMINI_API_KEY")

    # If not found, check Streamlit Cloud Secrets
    if not api_key:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except (KeyError, FileNotFoundError):
            api_key = None

    return api_key


def generate_security_report(incidents, telemetry):

    if incidents is None:
        incidents = []

    try:
        # Get API key
        api_key = get_api_key()

        if not api_key:
            raise ValueError(
                "Gemini API key is not configured."
            )

        # Initialize Gemini client
        client = genai.Client(api_key=api_key)

        # Prepare information for Gemini
        prompt = f"""
        You are a Drone Security Analyst AI.

        Analyze the following drone information.

        INCIDENT RECORDS:
        {json.dumps(incidents, indent=2)}

        If the incident list is empty, state that no video incidents
        have been recorded. Still analyze the available drone telemetry.

        DRONE TELEMETRY:
        {json.dumps(telemetry, indent=2)}

        Analyze:
        1. Detected security events.
        2. Drone altitude and speed.
        3. Remaining battery level.
        4. Any unusual telemetry values.
        5. Possible operational concerns.

        Important rules:
        - Do not assume detecting people or vehicles means a threat.
        - Do not invent events or evidence.
        - Treat unusual telemetry as an operational concern, not proof of an attack.
        - Recommend human verification.

        Return ONLY a valid JSON object containing:
        1. summary
        2. risk_level (High, Moderate, or Normal)
        3. analysis
        4. recommendations (list)
        """

        # Primary and fallback Gemini models
        models = [
            "gemini-3.8-flash",
            "gemini-3.5-flash-lite"
        ]

        response = None
        last_error = None

        for model_name in models:

            for attempt in range(2):

                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config={
                            "response_mime_type": "application/json"
                        }
                    )
                    break

                except Exception as e:
                    last_error = e

                    if "503" in str(e) or "429" in str(e):
                        time.sleep(3 * (attempt + 1))
                    else:
                        raise

            if response is not None:
                break

        if response is None:
            raise Exception(
                f"All Gemini model attempts failed: {last_error}"
            )

        report = json.loads(response.text)

        return {
            "summary": report["summary"],
            "risk_level": report["risk_level"],
            "analysis": report["analysis"],
            "recommendations": report["recommendations"],
            "ai_status": "Gemini AI Analysis Successful"
        }

    except Exception as e:

        return {
            "summary": "AI analysis could not be completed.",
            "risk_level": "Moderate",
            "analysis": f"Gemini API error: {str(e)}",
            "recommendations": [
                "Check your API key and internet connection.",
                "Review incidents manually."
            ],
            "ai_status": "AI Analysis Failed"
        }
