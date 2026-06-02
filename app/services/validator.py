from app.domain.schemas import Conversation, Role, ValidationIssue, ValidationReport


class ConversationValidator:
    def validate(self, conversation: Conversation) -> ValidationReport:
        issues: list[ValidationIssue] = []
        messages = conversation.messages

        if len(messages) < 2:
            issues.append(ValidationIssue(severity="error", message="Conversation must have at least two turns."))

        if messages and messages[0].role != Role.user:
            issues.append(ValidationIssue(severity="error", message="First message should be from the user.", turn_index=0))

        used_apps = set()
        for index, message in enumerate(messages):
            if message.tool_call:
                used_apps.add(message.tool_call.app)
                if index + 1 >= len(messages) or messages[index + 1].role != Role.tool:
                    issues.append(
                        ValidationIssue(
                            severity="error",
                            message="Assistant tool calls must be followed by a tool result message.",
                            turn_index=index,
                        )
                    )
            if message.role == Role.tool and index > 0 and messages[index - 1].tool_call is None:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        message="Tool result must follow an assistant tool call.",
                        turn_index=index,
                    )
                )

        declared_apps = set(conversation.apps_used)
        if used_apps != declared_apps:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    message="apps_used should match the apps actually called in the conversation.",
                )
            )

        if conversation.expected_outcome == "completed" and not any(m.role == Role.tool for m in messages):
            issues.append(
                ValidationIssue(severity="warning", message="Completed task has no tool evidence.")
            )

        score = max(0, 100 - sum(25 if issue.severity == "error" else 10 for issue in issues))
        return ValidationReport(
            conversation_id=conversation.id,
            passed=not any(issue.severity == "error" for issue in issues),
            score=score,
            issues=issues,
        )


conversation_validator = ConversationValidator()
