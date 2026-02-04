"""
#1 Email sending module
#2 Uses Gmail SMTP with app password
#3 Handles failures gracefully (no app crash)
"""

import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from logging_config.logger import get_logger

logger = get_logger("EmailSender")


class GmailEmailSender:
    """
    #4 Gmail SMTP email sender
    """

    def __init__(self):
        #5 Load credentials from environment
        self.sender_email = os.getenv("GMAIL_SENDER_EMAIL")
        self.app_password = os.getenv("GMAIL_APP_PASSWORD")

        if not self.sender_email or not self.app_password:
            raise EnvironmentError(
                "Gmail credentials missing. Set GMAIL_SENDER_EMAIL and GMAIL_APP_PASSWORD in .env"
            )

    def send_email(self, to_email: str, subject: str, html_body: str) -> None:
        """
        #6 Send HTML email
        #7 Logs errors instead of raising exceptions
        """

        logger.info("Preparing email for sending")

        message = MIMEMultipart("alternative")
        message["From"] = self.sender_email
        message["To"] = to_email
        message["Subject"] = subject

        message.attach(MIMEText(html_body, "html"))

        try:
            #8 Connect to Gmail SMTP
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(self.sender_email, self.app_password)
                server.send_message(message)

            logger.info(f"Email sent successfully to {to_email}")

        except smtplib.SMTPAuthenticationError as e:
            #9 Authentication failure (most common)
            logger.error("Gmail authentication failed")
            logger.error(str(e))
            logger.warning("Email NOT sent. Check Gmail App Password.")

        except Exception as e:
            #10 Safety net
            logger.error("Unexpected error while sending email")
            logger.error(str(e))
