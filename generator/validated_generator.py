"""
#1 Integration module
#2 Connects content generation with schema validation
#3 Ensures only valid email content moves forward
"""

from generator.content_generator import EmailContentGenerator
from validators.schema_validator import SchemaValidator
from logging_config.logger import get_logger

logger = get_logger("ValidatedGenerator")


class ValidatedEmailGenerator:
    """
    #4 Combines generation and validation
    """

    def __init__(self):
        self.generator = EmailContentGenerator()

    def generate_validated_email(self, user_input: str) -> dict:
        """
        #5 Generate email content
        #6 Validate against schema
        #7 Return only valid content
        """

        logger.info("Starting validated email generation")

        email_content = self.generator.generate(user_input)

        SchemaValidator.validate_email(email_content)

        logger.info("Email content validated successfully")

        return email_content
