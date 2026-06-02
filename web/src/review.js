import fs from "node:fs";

const filePath = process.argv[2] ?? "data/sample_conversations.json";
const raw = fs.readFileSync(filePath, "utf8");
const conversations = JSON.parse(raw);

function scoreConversation(conversation) {
  const issues = [];
  const messages = conversation.messages ?? [];
  const toolCalls = messages.filter((message) => message.tool_call);
  const toolResults = messages.filter((message) => message.role === "tool");

  if (messages.length < 2) issues.push("too few turns");
  if (messages[0]?.role !== "user") issues.push("first turn is not user");
  if (conversation.expected_outcome === "completed" && toolCalls.length === 0) {
    issues.push("completed task has no tool calls");
  }
  if (toolCalls.length !== toolResults.length) {
    issues.push("tool call/result count mismatch");
  }

  const score = Math.max(0, 100 - issues.length * 20);
  return { score, issues };
}

for (const conversation of conversations) {
  const report = scoreConversation(conversation);
  console.log(`${conversation.id}: ${report.score}/100 ${conversation.scenario_type}`);
  if (report.issues.length) {
    for (const issue of report.issues) console.log(`  - ${issue}`);
  }
}

const average = conversations.reduce((sum, item) => sum + scoreConversation(item).score, 0) / conversations.length;
console.log(`Average quality score: ${average.toFixed(1)}`);
