from .django_history import DjangoDatabaseChatMessageHistory
from .chain_core import stateless_chain
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.runnables.utils import ConfigurableFieldSpec

def get_session_history(session_id : str, user_id : int) -> DjangoDatabaseChatMessageHistory:
    """Factory function called by RunnableWithMessageHistory, scoped to the given session_id and user_id."""
    return DjangoDatabaseChatMessageHistory(session_id = session_id, user_id = user_id)

conversational_chain = RunnableWithMessageHistory(
    stateless_chain,
    get_session_history,
    input_messages_key = "input",
    history_messages_key = "chat_history",
    history_factory_config = [
        ConfigurableFieldSpec(
            id="session_id",
            annotation=str,
            name="Session ID",
            description="Unique identifier for the conversation session",
            default="",
            is_shared=True,
        ),
        ConfigurableFieldSpec(
            id="user_id",
            annotation=int,
            name="User ID",
            description="Unique identifier for the user",
            default=None,
            is_shared=True,
        ),
    ],
)