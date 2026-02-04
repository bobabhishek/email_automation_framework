"""
#1 Plain text email template renderer
#2 Used for CLI-friendly, evaluation-safe output
"""

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from logging_config.logger import get_logger


class EmailTemplateRenderer:
    """
    #3 Renders plain-text email templates
    """

    def __init__(self):
        self.logger = get_logger("TemplateRenderer")

        self.env = Environment(
            loader=FileSystemLoader("templates"),
            undefined=StrictUndefined,
            autoescape=False
        )

    def render(self, email_data: dict) -> str:
        """
        #4 Render plain-text email output
        """

        self.logger.info("Starting email template rendering (TEXT)")

        template = self.env.get_template("email_template.txt")
        rendered_output = template.render(**email_data)

        self.logger.info("Email template rendered successfully (TEXT)")
        return rendered_output
