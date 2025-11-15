from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import UserRateThrottle
from .models import ChatSession, Message
from .chain_wrapper import conversational_chain
import uuid

class ChatAPIView(APIView):
    """
    API view for the chatbot.
    - Requires Token Authentication.
    - Enforces User-based rate limiting.
    """
    
    permission_classes = [IsAuthenticated]
    throttle_classes = [UserRateThrottle]
    
    def post(self, request, *args, **kwargs):
        """Handles POST requests from the React frontend.
        Expects: {"message": "...", "session_id": "..." (optional)}
        Returns: {"response": "...", "session_id": "..."}
        """
        
        user_message = request.data.get("message")
        if not user_message:
            return Response(
                {"error": "Message content is required."},
                status=status.HTTP_400_BAD_REQUEST
            )
        session_id_str = request.data.get("session_id")
        user = request.user
        
        if session_id_str:
            try:
                session_id = uuid.UUID(session_id_str)
                session = ChatSession.objects.get(id = session_id, user = user)
            except (ValueError, ChatSession.DoesNotExist):
                return Response(
                    {"error": "Invalid session ID"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        else:
            session = ChatSession.objects.create(user = user)
            
        config = {
            'configurable': {
                'session_id': str(session.id),
                'user_id': user.id,
            }
        }
        
        try:
            response_content = conversational_chain.invoke(
                {"input": user_message},
                config = config
            )
            
            # Extract content from AIMessage object to preserve formatting
            if hasattr(response_content, 'content'):
                response_text = response_content.content
            else:
                response_text = str(response_content)
            
            return Response (
                {
                    'response': response_text,
                    "session_id": str(session.id)
                },
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"error": f"Error processing request: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class SessionListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        sessions = ChatSession.objects.filter(user=request.user).order_by("-created_at")
        session_data = [
            {
                "id": str(s.id),
                "created_at": s.created_at,
            }
            for s in sessions
        ]
        return Response(session_data)
    
class SessionHistoryAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, session_id):
        try:
            session = ChatSession.objects.get(id = session_id, user = request.user)
        except ChatSession.DoesNotExist:
            return Response({"error": "Session not found"}, status = 404)
        
        messages = Message.objects.filter(session = session).order_by("created_at")
        
        history = [
            {
                "sender": msg.sender,
                "content": msg.content,
                "created_at": msg.created_at
            }
            for msg in messages
        ]
        
        return Response(history)
    
class DeleteSessionAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def delete(self, request, session_id):
        try:
            session = ChatSession.objects.get(id = session_id, user = request.user)
        except ChatSession.DoesNotExist:
            return Response({"error": "Session not found"}, status = 404)
        
        session.delete()
        return Response({"message": "Session deleted successfully"})