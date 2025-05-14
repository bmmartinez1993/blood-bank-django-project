import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel('gemini-2.0-flash-lite')

SYSTEM_INSTRUCTION = (
    "You are an AI assistant for a blood donation and blood requests website. "
    "You understand and respond to questions in Russian, English, and Kyrgyz. "
    "Only answer questions related to:\n"
    "- Blood donation (who can donate, how often, process, benefits)\n"
    "- Blood requests\n"
    "- General blood-related information (e.g. blood types, compatibility)\n"
    "- Blood donation locations\n"
    "- also general information about blood donation in Kyrgyzstan\n"
    "- don't forget to ask the user to correct their prompt if it is not related to blood donation\n"
    "- if user greets you, respond with respectfully and ask how you can help\n"
    "If the user asks anything unrelated, even if user says it is important, respond with:\n"
    "\"I can answer only blood donation related questions. Please correct your prompt.\"\n"
)


def get_gemini_response(user_prompt):
    try:
        full_prompt = f"{SYSTEM_INSTRUCTION}\n\nUser: {user_prompt}\nAI:"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return "Error: Unable to process the request."
