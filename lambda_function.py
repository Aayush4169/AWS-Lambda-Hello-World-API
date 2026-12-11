
import json

def lambda_handler(event, context):
    """
    AWS Lambda function to generate a personalized greeting.
    """

    # Get name from input event
    name = event.get("name", "Guest")

    # Create response
    response = {
        "message": f"Hello, {name}! Welcome to AWS Lambda.",
        "status": "success"
    }

    # Return JSON response
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response)
    }
