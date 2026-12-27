"""Example AWS Lambda handler with basic input validation."""

import json

def lambda_handler(event, context):
    if not isinstance(event, dict):
        return {
            "statusCode": 400,
            "headers": {"content-type": "application/json"},
            "body": json.dumps({"error": "Event must be a JSON object"}),
        }

    name = event.get("name", "world")
    if not isinstance(name, str) or not name.strip():
        name = "world"

    return {
        "statusCode": 200,
        "headers": {"content-type": "application/json"},
        "body": json.dumps({"message": f"Hello, {name.strip()}!"}),
    }
