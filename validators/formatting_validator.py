"""
#1 Formatting validation module
#2 Ensures email content follows formatting rules
#3 Catches issues not covered by schema validation
"""

from logging_config.logger import get_logger

logger = get_logger("FormattingValidator")


class FormattingValidator:
    """
    #4 Validates formatting and consistency rules
    """

    @staticmethod
    def validate_subject(subject: str) -> bool:
        """
        #5 Subject length and newline validation
        """

        logger.info("Validating subject formatting")

        if len(subject) > 78:
            logger.error("Subject exceeds 78 characters")
            raise ValueError("Subject line exceeds 78 characters")

        if "\n" in subject:
            logger.error("Subject contains newline")
            raise ValueError("Subject contains invalid newline")

        logger.info("Subject formatting PASSED")
        return True

    @staticmethod
    def validate_cta_url(url: str) -> bool:
        """
        #6 CTA URL validation
        """

        logger.info("Validating CTA URL")

        if not url.startswith(("http://", "https://")):
            logger.error("CTA URL is invalid")
            raise ValueError("CTA URL must start with http:// or https://")

        logger.info("CTA URL formatting PASSED")
        return True
