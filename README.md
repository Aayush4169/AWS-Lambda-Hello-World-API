
# AWS Lambda - Hello World API

## Project Description
This project demonstrates a serverless application
using Python and AWS Lambda.

The function accepts a user's name as input and
returns a personalized greeting in JSON format.

## Technologies Used
- Python
- AWS Lambda
- JSON
- Amazon API Gateway (optional)

## Features
- Accepts user input.
- Processes input using Python.
- Returns a JSON response.
- Uses serverless execution.

## Sample Input
{
    "name": "Aayush"
}

## Sample Output
{
    "message": "Hello, Aayush! Welcome to AWS Lambda.",
    "status": "success"
}

## AWS Implementation
The Python function can be deployed on AWS Lambda.
An API Gateway can optionally be connected to expose
the function through an HTTP endpoint.
