from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from typing import List
from src.utils.settings import settings


def get_mail_config() -> ConnectionConfig:
    """Build mail configuration from environment settings."""
    if not (settings.MAIL_USERNAME and settings.MAIL_PASSWORD and settings.MAIL_FROM):
        raise RuntimeError(
            "Mail settings (MAIL_USERNAME, MAIL_PASSWORD, MAIL_FROM) are not configured."
        )

    return ConnectionConfig(
        MAIL_USERNAME=settings.MAIL_USERNAME,
        MAIL_PASSWORD=settings.MAIL_PASSWORD,
        MAIL_FROM=settings.MAIL_FROM,
        MAIL_PORT=settings.MAIL_PORT,
        MAIL_SERVER=settings.MAIL_SERVER,
        MAIL_FROM_NAME=settings.MAIL_FROM_NAME,
        MAIL_STARTTLS=settings.MAIL_STARTTLS,
        MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
        USE_CREDENTIALS=True,
        VALIDATE_CERTS=True,
    )


async def send_email(emails: List[str]):
    html = """<p>Hi, Thank For Registration, Our team will connect you soon !</p>"""

    message = MessageSchema(
        subject="Registration Confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html,
    )

    fm = FastMail(get_mail_config())
    await fm.send_message(message)
    print({"message": "email has been sent"})
    return {"message": "email has been sent"}
