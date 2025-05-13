from django.shortcuts import render
from django.http import JsonResponse
from .helpers import get_gemini_response


def chat_page(request):
    return render(request, 'ai_chat/chat.html')


def get_ai_response(request):
    user_message = request.GET.get("message", "")
    ai_response = get_gemini_response(user_message)
    return JsonResponse({"response": ai_response})
