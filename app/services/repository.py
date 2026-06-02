from app.domain.schemas import Conversation


class ConversationRepository:
    def __init__(self) -> None:
        self._items: dict[str, Conversation] = {}

    def save(self, conversation: Conversation) -> None:
        self._items[conversation.id] = conversation

    def get(self, conversation_id: str) -> Conversation | None:
        return self._items.get(conversation_id)

    def list(self) -> list[Conversation]:
        return list(self._items.values())

    def clear(self) -> None:
        self._items.clear()


conversation_repository = ConversationRepository()
