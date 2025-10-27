from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import smtplib
from email.mime.text import MIMEText
from mangum import Mangum
import socket
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

@app.post("/send-email")
async def send_email(request: Request):
    try:
        data = await request.json()
        receiver_email = data.get("receiver_email")
        subject = data.get("subject")
        body_text = data.get("body_text")

        if not all([receiver_email, subject, body_text]):
            return JSONResponse(
                status_code=400,
                content={"message": "Missing fields"}
            )

        sender_email = os.getenv("EMAIL")
        sender_password = os.getenv("PASSWORD")

        msg = MIMEText(body_text)
        msg["Subject"] = subject
        msg["From"] = sender_email # type: ignore
        msg["To"] = receiver_email

        socket.setdefaulttimeout(10)  # stop hanging

        with smtplib.SMTP("smtp.ethereal.email", 587, timeout=10) as server:
            server.starttls()
            server.login(sender_email, sender_password) # type: ignore
            server.send_message(msg)

        return JSONResponse({"message": "Email sent successfully"})

    except (socket.timeout, smtplib.SMTPException) as e:
        return JSONResponse(
            status_code=500,
            content={"message": "SMTP Timeout or Error", "error": str(e)}
        )

handler = Mangum(app)
