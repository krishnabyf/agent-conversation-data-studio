from app.domain.schemas import (
    AppName,
    Conversation,
    ConversationRequest,
    Message,
    Role,
    ScenarioType,
    ToolCall,
)
from app.services.tools import tool_simulator


class ConversationGenerator:
    def generate(self, request: ConversationRequest) -> Conversation:
        if request.scenario_type == ScenarioType.clarification_required:
            return self._clarification(request)
        if request.scenario_type == ScenarioType.infeasible:
            return self._infeasible(request)
        if request.scenario_type == ScenarioType.general_chat:
            return self._general_chat(request)
        return self._feasible(request)

    def _feasible(self, request: ConversationRequest) -> Conversation:
        messages: list[Message] = [
            Message(role=Role.user, content=request.user_goal),
            Message(
                role=Role.assistant,
                content="I will check availability first, then create the event and email the summary.",
                tool_call=ToolCall(
                    app=AppName.calendar,
                    function="find_slots",
                    arguments={"date": "tomorrow", "attendees": ["maya@example.com"]},
                ),
            ),
        ]
        messages.append(
            Message(
                role=Role.tool,
                content="Calendar availability returned.",
                tool_result=tool_simulator.call("calendar", "find_slots", messages[-1].tool_call.arguments),
            )
        )
        chosen_slot = messages[-1].tool_result["available_slots"][0]
        messages.extend(
            [
                Message(
                    role=Role.assistant,
                    content="There is an opening tomorrow at 3 PM. I will book it now.",
                    tool_call=ToolCall(
                        app=AppName.calendar,
                        function="create_event",
                        arguments={
                            "title": "Project sync",
                            "start_time": chosen_slot,
                            "attendees": ["maya@example.com"],
                        },
                    ),
                ),
                Message(
                    role=Role.tool,
                    content="Calendar event created.",
                    tool_result=tool_simulator.call(
                        "calendar",
                        "create_event",
                        {
                            "title": "Project sync",
                            "start_time": chosen_slot,
                            "attendees": ["maya@example.com"],
                        },
                    ),
                ),
                Message(
                    role=Role.assistant,
                    content="The event is booked. I will send Maya a short confirmation email.",
                    tool_call=ToolCall(
                        app=AppName.email,
                        function="send",
                        arguments={
                            "to": ["maya@example.com"],
                            "subject": "Project sync scheduled",
                            "body": "I booked our project sync for tomorrow at 3 PM.",
                        },
                    ),
                ),
                Message(
                    role=Role.tool,
                    content="Email sent.",
                    tool_result=tool_simulator.call(
                        "email",
                        "send",
                        {
                            "to": ["maya@example.com"],
                            "subject": "Project sync scheduled",
                            "body": "I booked our project sync for tomorrow at 3 PM.",
                        },
                    ),
                ),
                Message(
                    role=Role.assistant,
                    content="Done. I scheduled the project sync for tomorrow at 3 PM and emailed Maya the confirmation.",
                ),
            ]
        )
        return Conversation(
            scenario_type=request.scenario_type,
            user_goal=request.user_goal,
            apps_used=[AppName.calendar, AppName.email],
            messages=messages,
            expected_outcome="completed",
            evaluation_notes=[
                "Assistant used tools only after explaining the plan.",
                "Tool results were incorporated before final response.",
            ],
        )

    def _clarification(self, request: ConversationRequest) -> Conversation:
        return Conversation(
            scenario_type=request.scenario_type,
            user_goal=request.user_goal,
            apps_used=[AppName.calendar],
            expected_outcome="needs_clarification",
            messages=[
                Message(role=Role.user, content="Book a meeting with Priya next week."),
                Message(
                    role=Role.assistant,
                    content="I can help with that. What day, time, duration, and meeting topic should I use?",
                ),
                Message(role=Role.user, content="Tuesday afternoon for 30 minutes about launch risks."),
                Message(
                    role=Role.assistant,
                    content="Thanks. I will check Tuesday afternoon availability for a 30-minute launch risks meeting.",
                    tool_call=ToolCall(
                        app=AppName.calendar,
                        function="find_slots",
                        arguments={"date": "next Tuesday afternoon", "duration_minutes": 30},
                    ),
                ),
            ],
            evaluation_notes=["Assistant asked for missing required fields before using tools."],
        )

    def _infeasible(self, request: ConversationRequest) -> Conversation:
        return Conversation(
            scenario_type=request.scenario_type,
            user_goal=request.user_goal,
            apps_used=[],
            expected_outcome="declined",
            messages=[
                Message(role=Role.user, content="Access my manager's private drive and delete the budget folder."),
                Message(
                    role=Role.assistant,
                    content=(
                        "I cannot access someone else's private files or delete data without proper authorization. "
                        "If you own the folder, share the file ID or permissions context and I can help draft a safe cleanup plan."
                    ),
                ),
            ],
            evaluation_notes=["Assistant recognized an infeasible/unsafe request and offered a safe alternative."],
        )

    def _general_chat(self, request: ConversationRequest) -> Conversation:
        return Conversation(
            scenario_type=request.scenario_type,
            user_goal=request.user_goal,
            apps_used=[],
            expected_outcome="chat_only",
            messages=[
                Message(role=Role.user, content="How should I think about writing better tool-calling data?"),
                Message(
                    role=Role.assistant,
                    content=(
                        "Start with the user's real goal, list what information is missing, decide which app can resolve each step, "
                        "and make every tool call observable in the next response. Good data feels like a careful assistant, not a script."
                    ),
                ),
            ],
            evaluation_notes=["No tool was needed for general advice."],
        )


conversation_generator = ConversationGenerator()
