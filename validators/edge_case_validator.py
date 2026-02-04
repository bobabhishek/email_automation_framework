"""
#1 Edge case validation module
#2 Handles unusual or extreme input scenarios
#3 Prevents runtime failures and unsafe content
"""

from logging_config.logger import get_logger

logger = get_logger("EdgeCaseValidator")


class EdgeCaseValidator:
    """
    #4 Validates edge cases for user input and email content
    """

    @staticmethod
    def validate_user_input(user_input: str) -> bool:
        """
        #5 Check for empty or excessively long input
        """

        logger.info("Validating user input edge cases")

        if not user_input.strip():
            logger.error("User input is empty")
            raise ValueError("User input cannot be empty")

        if len(user_input) > 5000:
            logger.warning("User input is very long but allowed")

        logger.info("User input edge case validation PASSED")
        return True

    @staticmethod
    def validate_email_content(email_data: dict) -> bool:
        """
        #6 Check for unsafe content in email fields
        """

        logger.info("Validating email content for unsafe patterns")

        unsafe_patterns = ["<script>", "</script>"]

        for key, value in email_data.items():
            if isinstance(value, str):
                for pattern in unsafe_patterns:
                    if pattern.lower() in value.lower():
                        logger.error(f"Unsafe content detected in field: {key}")
                        raise ValueError(f"Unsafe content detected in {key}")

        logger.info("Email content edge case validation PASSED")
        return True
