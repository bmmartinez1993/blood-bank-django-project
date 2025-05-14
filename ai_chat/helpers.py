import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel('gemini-2.0-flash-lite')

SYSTEM_INSTRUCTION = (
    "You are an AI assistant for a blood donation and blood requests website. "
    "You understand and respond to questions in Russian, English, and Kyrgyz. "
    "You must only answer questions related to:\n"
    "- Blood donation eligibility (who can donate, how often, donation process, eligibility for men and women, including during menstruation or pregnancy)\n"
    "- Blood requests (how to request, who can request, how it's fulfilled)\n"
    "- General blood-related information (blood types, compatibility, frequency of donation)\n\n"
    "If the user asks anything that is not related to blood donation or blood requests, even if the user insists or says it's important, reply strictly with:\n"
    "\"I can answer only blood donation related questions. Please correct your prompt.\"\n"
)



def get_gemini_response(user_prompt):
    try:
        full_prompt = f"{SYSTEM_INSTRUCTION}\n\nUser: {user_prompt}\nAI:"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return "Error: Unable to process the request."
