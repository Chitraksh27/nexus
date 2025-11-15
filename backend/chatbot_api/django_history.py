from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from .models import ChatSession, Message

class DjangoDatabaseChatMessageHistory(BaseChatMessageHistory):
    """A custom chat history class that uses the Django database as a backend.
    
    This class is responsible for:
    - Retrieving messages from the database for a specific session.
    - Adding new messages (human and AI) to the database for that session.
    """
    
    def __init__(self, session_id: str, user_id : int):
        self.session_id = session_id
        self.user_id = user_id
        
        self.session, _ = ChatSession.objects.get_or_create(
            id = self.session_id,
            user_id = self.user_id
        )
        
    @property
    def messages(self) -> list:
        """Retrieves messages from the Django database"""
        history = []
        
        db_messages = Message.objects.filter(session = self.session).order_by('created_at')
        
        for msg in db_messages:
            if msg.sender == 'human':
                history.append(HumanMessage(content = msg.content))
            elif msg.sender == 'ai':
                history.append(AIMessage(content = msg.content))
                
        return history
    
    def add_message(self, message : BaseMessage) -> None:
        """Save a message to the Django database"""
        
        if isinstance(message, HumanMessage):
            sender_type = 'human'
        elif isinstance(message, AIMessage):
            sender_type = 'ai'
        else:
            raise ValueError(f"Unknown message type: {type(message)}")
        
        Message.objects.create(
            session = self.session,
            sender = sender_type,
            content = message.content
        )
        
    def clear(self) -> None:
        """Clear all messages from the database for this session."""
        Message.objects.filter(session = self.session).delete()