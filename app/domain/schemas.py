from enum import StrEnum
from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field, model_validator


class AppName(StrEnum):
    calendar = "calendar"
    email = "email"
    maps = "maps"
    drive = "drive"


class ScenarioType(StrEnum):
    feasible = "feasible"
    clarification_required = "clarification_required"
    infeasible = "infeasible"
    general_chat = "general_chat"


class Role(StrEnum):
    user = "user"
    assistant = "assistant"
    tool = "tool"


class ToolCall(BaseModel):
    app: AppName
    function: str
    arguments: dict[str, Any]


class Message(BaseModel):
    role: Role
    content: str
    tool_call: ToolCall | None = None
    tool_result: dict[str, Any] | None = None

    @model_validator(mode="after")
    def validate_tool_payload(self) -> "Message":
        if self.role == Role.assistant and self.tool_result is not None:
            raise ValueError("Assistant messages cannot contain tool_result")
        if self.role == Role.tool and self.tool_result is None:
            raise ValueError("Tool messages must contain tool_result")
        return self


class ConversationRequest(BaseModel):
    scenario_type: ScenarioType = ScenarioType.feasible
    user_goal: str = Field(default="Schedule a meeting and send a summary email.")
    include_correction: bool = False


class Conversation(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    scenario_type: ScenarioType
    user_goal: str
    apps_used: list[AppName]
    messages: list[Message]
    evaluation_notes: list[str]
    expected_outcome: Literal["completed", "needs_clarification", "declined", "chat_only"]


class ValidationIssue(BaseModel):
    severity: Literal["error", "warning"]
    message: str
    turn_index: int | None = None


class ValidationReport(BaseModel):
    conversation_id: str
    passed: bool
    score: int = Field(ge=0, le=100)
    issues: list[ValidationIssue]
