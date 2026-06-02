# Practice From Scratch

Use this workflow to prepare for Turing Agent Completion data tasks.

## 1. Understand The User Goal

Ask: what does the user actually want completed? Do not jump to tools immediately.

Example:

User: "Can you help me prepare for tomorrow's client call?"

Possible hidden steps:

- Find the meeting on calendar.
- Search drive for relevant notes.
- Draft an email summary.
- Ask a clarification if client name or meeting time is missing.

## 2. Choose The Scenario Type

- Feasible: assistant can complete the task with available tools.
- Clarification required: assistant needs missing fields before tool use.
- Infeasible: assistant must decline or explain limitation.
- General chat: no tool should be used.

## 3. Plan Tool Calls

A good tool call has:

- correct app
- correct function
- minimal required arguments
- no made-up private data
- clear connection to previous user turns

Bad example:

Assistant calls calendar without knowing date or attendee.

Good example:

Assistant asks: "Which Priya and what duration should I use?"

## 4. Simulate Tool Results

Tool results should be realistic and structured.

Example:

{
  "ok": true,
  "available_slots": ["2026-06-04T15:00:00"]
}

## 5. Continue Naturally

After a tool result, the assistant should use it. Do not ignore tool output.

Good response:

"I found a 3 PM slot tomorrow. I will book it now."

## 6. Quality Checklist

- First turn is user.
- Every tool call is followed by a tool result.
- Assistant does not call tools for general chat.
- Assistant asks clarifying questions when required fields are missing.
- Assistant declines unsafe or impossible requests.
- Final answer summarizes completion clearly.
- JSON is valid and consistent.

## 7. Interview Explanation

Say this:

"I model the user's real goal first, then decide whether a tool is required. I only call tools when the available context is enough. If data is missing, I ask a clarification. If a request is infeasible or unsafe, I decline and provide a safe next step. I validate every dialogue for turn order, tool call/result pairing, and whether the final answer reflects the tool output."
