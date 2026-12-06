
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


def send_email(to_email, subject, body):

    message = EmailMessage()

    message["From"] = os.getenv("EMAIL_ADDRESS")
    message["To"] = to_email
    message["Subject"] = subject

    message.set_content(body)

    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    username = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    if not all([host, username, password]):
        return {
            "success": False,
            "message": "Email configuration is missing."
        }

    try:
        with smtplib.SMTP(host, port, timeout=15) as server:

            server.starttls()
            server.login(username, password)
            server.send_message(message)

        return {
            "success": True,
            "message": "Email sent successfully."
        }

    except Exception:
        return {
            "success": False,
            "message": "Email could not be sent."
        }
