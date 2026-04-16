import google.generativeai as genai
import os

# Load API key from environment variable
# (set using: export GEMINI_API_KEY="your_key")
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Using fast + cheap Gemini model
model = genai.GenerativeModel("gemini-3.1-flash-lite-preview")


def summarize(text):
    """
    This function:
    - Takes raw email text
    - Sends it to Gemini AI
    - Returns structured summary
    """

    # Edge case: empty content
    if not text.strip():
        return "No content to summarize"

    # Prompt defines HOW AI should summarize
    # This is very important → controls output quality
    prompt = f"""
You are a system design expert.

Summarize this ByteByteGo and Pragmatic Engineer newsletter into:
- 4-5 bullet points
- Focus on system design concepts
- Include architecture patterns and trade-offs
- Keep it concise and useful for revision
-If diagrams included please add that too

Newsletter:
{text[:4000]}   # limit text to avoid token overflow
"""

    try:
        # Send request to Gemini
        response = model.generate_content(prompt)

        # Return AI-generated summary
        return response.text

    except Exception as e:
        # Handle API failures gracefully
        return f"Error in summarization: {str(e)}"