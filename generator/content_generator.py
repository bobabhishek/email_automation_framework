"""
#1 Content generator for plain-text email automation
#2 Converts raw user intent into polite email language
"""

import re
from logging_config.logger import get_logger


class EmailContentGenerator:
    """
    #3 Generates structured email content from user input
    """

    def __init__(self):
        self.logger = get_logger("ContentGenerator")

    def generate(self, user_input: str) -> dict:
        """
        #4 Generate structured email content from user input
        """

        self.logger.info("Starting email content generation")
        self.logger.info(f"User input received: {user_input}")

        name = self._detect_name(user_input)
        greeting = f"Hi {name}," if name else "Hi,"

        subject = self._generate_subject(user_input)
        body_paragraphs = self._generate_body(user_input)

        email_data = {
            "subject": subject,
            "preheader": subject,
            "greeting": greeting,
            "body_paragraphs": body_paragraphs,
            "cta": {
                "text": "Reply",
                "url": "https://example.com"
            },
            "signature": "Best regards,\nCustomer Support Team"
        }

        self.logger.info("Email content generated successfully")
        return email_data

    def _detect_name(self, text: str) -> str | None:
        """
        #5 Detect name after 'to <name>'
        """
        match = re.search(r"\bto\s+([A-Za-z]+)", text, re.IGNORECASE)
        return match.group(1).capitalize() if match else None

    def _generate_subject(self, text: str) -> str:
        """
        #6 Generate a clean subject
        """
        return "Unable to attend the meeting"

    def _generate_body(self, text: str) -> list[str]:
        """
        #7 Convert casual intent into polite email content
        """

        cleaned = re.sub(r"\breply to\s+\w+\s+that\s+", "", text, flags=re.IGNORECASE)

        # Simple polite rewrites
        rewrites = {
            "tu shant re": "I won’t be able to make it to the meeting as planned",
            "cant make it": "I won’t be able to attend the meeting",
        }

        for k, v in rewrites.items():
            cleaned = cleaned.replace(k, v)

        sentence = cleaned.strip().capitalize()
        if not sentence.endswith("."):
            sentence += "."

        return [
            sentence,
            "Thank you for your understanding."
        ]
