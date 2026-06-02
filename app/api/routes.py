from fastapi import APIRouter, HTTPException

from app.domain.schemas import Conversation, ConversationRequest, ValidationReport
from app.services.generator import conversation_generator
from app.services.repository import conversation_repository
from app.services.validator import conversation_validator

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "agent-conversation-data-studio"}


@router.get("/playbook")
def playbook() -> dict[str, list[str]]:
    return {
        "quality_principles": [
            "Every tool call must be justified by user intent and prior context.",
            "Assistant should ask a clarification question when required fields are missing.",
            "Infeasible tasks should be declined with a useful next step.",
            "Tool results must influence the next assistant response.",
            "Dialogues should be natural, multi-turn, and internally consistent.",
        ],
        "available_tools": ["calendar", "email", "maps", "drive"],
    }


@router.post("/conversations", response_model=Conversation)
def create_conversation(request: ConversationRequest) -> Conversation:
    conversation = conversation_generator.generate(request)
    conversation_repository.save(conversation)
    return conversation


@router.get("/conversations", response_model=list[Conversation])
def list_conversations() -> list[Conversation]:
    return conversation_repository.list()


@router.get("/conversations/{conversation_id}", response_model=Conversation)
def get_conversation(conversation_id: str) -> Conversation:
    conversation = conversation_repository.get(conversation_id)
    if conversation is None:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation


@router.post("/validate", response_model=ValidationReport)
def validate_conversation(conversation: Conversation) -> ValidationReport:
    return conversation_validator.validate(conversation)
