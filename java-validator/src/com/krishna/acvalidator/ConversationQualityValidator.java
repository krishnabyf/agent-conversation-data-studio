package com.krishna.acvalidator;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class ConversationQualityValidator {
    public static void main(String[] args) throws IOException {
        String file = args.length > 0 ? args[0] : "data/sample_conversations.json";
        String json = Files.readString(Path.of(file));
        int errors = 0;

        errors += require(json.contains("\"messages\""), "Missing messages array");
        errors += require(json.contains("\"tool_call\""), "No tool_call examples found");
        errors += require(json.contains("\"tool_result\""), "No tool_result examples found");
        errors += require(json.contains("\"expected_outcome\""), "Missing expected_outcome labels");
        errors += require(json.contains("clarification_required"), "Missing clarification scenario");
        errors += require(json.contains("infeasible"), "Missing infeasible scenario");

        if (errors > 0) {
            System.err.println("Conversation dataset failed validation with " + errors + " issue(s).");
            System.exit(1);
        }

        System.out.println("Conversation dataset passed Java validator checks.");
    }

    private static int require(boolean condition, String message) {
        if (!condition) {
            System.err.println("ERROR: " + message);
            return 1;
        }
        return 0;
    }
}
