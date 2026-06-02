from datetime import datetime, timedelta
from typing import Any


class ToolSimulator:
    def call(self, app: str, function: str, arguments: dict[str, Any]) -> dict[str, Any]:
        handler = getattr(self, f"_{app}_{function}", None)
        if handler is None:
            return {"ok": False, "error": f"Unsupported tool: {app}.{function}"}
        return handler(arguments)

    def _calendar_find_slots(self, arguments: dict[str, Any]) -> dict[str, Any]:
        date = arguments.get("date", "tomorrow")
        start = datetime(2026, 6, 4, 15, 0)
        return {
            "ok": True,
            "date": date,
            "available_slots": [
                (start + timedelta(hours=i)).strftime("%Y-%m-%dT%H:%M:%S") for i in range(3)
            ],
        }

    def _calendar_create_event(self, arguments: dict[str, Any]) -> dict[str, Any]:
        return {
            "ok": True,
            "event_id": "evt_48291",
            "title": arguments.get("title", "Meeting"),
            "start_time": arguments.get("start_time"),
            "attendees": arguments.get("attendees", []),
        }

    def _email_send(self, arguments: dict[str, Any]) -> dict[str, Any]:
        recipients = arguments.get("to", [])
        if not recipients:
            return {"ok": False, "error": "Missing recipient"}
        return {"ok": True, "message_id": "msg_91021", "to": recipients}

    def _maps_get_route(self, arguments: dict[str, Any]) -> dict[str, Any]:
        origin = arguments.get("origin")
        destination = arguments.get("destination")
        if not origin or not destination:
            return {"ok": False, "error": "Origin and destination are required"}
        return {"ok": True, "duration_minutes": 34, "distance_km": 18.4}

    def _drive_search(self, arguments: dict[str, Any]) -> dict[str, Any]:
        query = arguments.get("query", "")
        return {
            "ok": True,
            "query": query,
            "files": [
                {"id": "file_77", "name": "Q2 Launch Brief.docx"},
                {"id": "file_81", "name": "Customer Escalation Notes.pdf"},
            ],
        }


tool_simulator = ToolSimulator()
