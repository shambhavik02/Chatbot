from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ChatMessage
from .serializers import ChatMessageSerializer
from google import genai
from google.genai import types

# Initialize the new Client
client = genai.Client(api_key="abc")

def get_bot_response(user_msg):
    try:
        # The new package uses client.models.generate_content
        response = client.models.generate_content(
            model='gemini-2.5-flash', # Faster and completely supported in the new SDK
            contents=user_msg,
            config=types.GenerateContentConfig(
                system_instruction="You are a friendly, helpful, and conversational AI assistant. Keep your answers concise, natural, and conversational. Avoid using long bulleted lists, points, or long paragraphs unless the user explicitly asks for them. Give your answer accordingly to the user's prompt in a chat-like manner."
            )
        )
        return response.text
    except Exception as e:
        # Fallback error message if the API key is not configured or fails
        if "API_KEY_INVALID" in str(e) or "YOUR_API_KEY" in str(e):
            return "Please enter a valid Google Gemini API Key in `chat/views.py`."
        return f"I'm sorry, I encountered an error connecting to my AI brain. (Error: {str(e)})"

class ChatAPIView(APIView):
    def get(self, request):
        if request.query_params.get('action') == 'get_sessions':
            # Get distinct sessions with their first user message as a title
            sessions = []
            session_ids = ChatMessage.objects.values_list('session_id', flat=True).distinct()
            for sid in session_ids:
                first_msg = ChatMessage.objects.filter(session_id=sid).order_by('timestamp').first()
                title = first_msg.user_message[:30] + '...' if first_msg and len(first_msg.user_message) > 30 else (first_msg.user_message if first_msg else sid)
                sessions.append({"session_id": sid, "title": title})
            
            # Reverse to show newest first (basic heuristic)
            return Response(sessions[::-1])
            
        session_id = request.query_params.get('session_id', 'default')
        messages = ChatMessage.objects.filter(session_id=session_id).order_by('timestamp')
        serializer = ChatMessageSerializer(messages, many=True)
        return Response(serializer.data)

    def post(self, request):
        user_message = request.data.get('user_message', '')
        session_id = request.data.get('session_id', 'default')
        if not user_message:
            return Response({'error': 'Message cannot be empty.'}, status=status.HTTP_400_BAD_REQUEST)
        
        bot_response = get_bot_response(user_message)
        
        chat_message = ChatMessage.objects.create(
            session_id=session_id,
            user_message=user_message,
            bot_response=bot_response
        )
        
        serializer = ChatMessageSerializer(chat_message)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def delete(self, request):
        # Clear specific chat history or all
        session_id = request.data.get('session_id') or request.query_params.get('session_id')
        if session_id:
            ChatMessage.objects.filter(session_id=session_id).delete()
        else:
            ChatMessage.objects.all().delete()
        return Response({'message': 'Chat history cleared successfully.'}, status=status.HTTP_204_NO_CONTENT)

def home_view(request):
    return render(request, 'home.html')

def chat_view(request):
    return render(request, 'chat.html')
