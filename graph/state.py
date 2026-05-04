from models.schema import LevinState

def make_initial_state(message: str, session_id: str = "default") -> dict:
    """Create a fresh state dict for a new user message."""
    return LevinState(
        user_message=message,
        session_id=session_id,
    ).model_dump()