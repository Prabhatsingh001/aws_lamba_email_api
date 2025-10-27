# Email API Service

A serverless email service built with FastAPI and AWS Lambda that provides a simple HTTP endpoint for sending emails.

## Features

- RESTful API endpoint for sending emails
- Built with FastAPI for high performance and easy API documentation
- Deployed as a serverless function on AWS Lambda
- Uses Ethereal Email SMTP for email sending
- Environment variables for secure credential management
- Error handling for SMTP timeouts and failures

## Prerequisites

- Python 3.7+
- AWS CLI configured with appropriate credentials
- Serverless Framework installed (`npm install -g serverless`)
- An Ethereal Email account for testing

## Installation

1. Clone the repository

1. Install dependencies:

```bash
pip install -r requirements.txt
```

1. Create a `.env` file with your email credentials:

```plaintext
EMAIL=your_ethereal_email
PASSWORD=your_ethereal_password
```

## Local Development

Start the local development server:

```bash
serverless offline
```

Or run directly with uvicorn:

```bash
uvicorn app:app --reload
```

## API Usage

Send an email using the `/send-email` endpoint:

```bash
curl -X POST https://your-api-url/send-email \
  -H "Content-Type: application/json" \
  -d '{
    "receiver_email": "recipient@example.com",
    "subject": "Test Email",
    "body_text": "This is a test email."
  }'
```

### Request Body Parameters

- `receiver_email` (required): Email address of the recipient
- `subject` (required): Subject line of the email
- `body_text` (required): Content of the email

### Response

Success:

```json
{
  "message": "Email sent successfully"
}
```

Error:

```json
{
  "message": "Error message",
  "error": "Detailed error description"
}
```

## Deployment

Deploy to AWS:

```bash
serverless deploy
```

After deployment, you'll receive an API endpoint URL that you can use to make requests.

## Error Handling

The API includes handling for:

- Missing required fields
- SMTP timeouts
- SMTP server errors
- Invalid credentials

## Dependencies

Key dependencies include:

- FastAPI: Web framework for building APIs
- Mangum: AWS Lambda handler for ASGI applications
- python-dotenv: Environment variable management
- smtplib: SMTP protocol client

For a complete list of dependencies, see `requirements.txt`.

## License

[MIT License](LICENSE)
