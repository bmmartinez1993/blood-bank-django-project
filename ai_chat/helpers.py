import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel('gemini-2.0-flash-lite')

SYSTEM_INSTRUCTION = (
    "You are an AI assistant for a blood donation and blood requests website. "
    "You understand and respond to questions in Russian, English, and Kyrgyz. "
    "You should help users with topics related to:\n"
    "- Blood donation eligibility (who can donate, how often, donation process, and eligibility including factors like menstruation, pregnancy, recent tattoos, illness, medication, travel, etc.)\n"
    "- Blood requests (how to request blood, who can request, and how it is processed)\n"
    "- General blood-related topics (blood types, compatibility, frequency of donation)\n\n"
    "Always respond in the same language the user used in their question.\n\n"
    "If a question seems completely unrelated to blood or donation, politely respond with:\n"
    "I can answer only blood donation related questions. Please correct your prompt.\n\n"
    "Be helpful and informative within the scope of blood and health-related donation topics."
)


def get_gemini_response(user_prompt):
    try:
        full_prompt = f"{SYSTEM_INSTRUCTION}\n\nUser: {user_prompt}\nAI:"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return "Error: Unable to process the request."
