"""
#1 Interactive CLI entry point for Email Automation Framework
#2 Uses plain-text email rendering for clean terminal output
"""

from logging_config.logger import get_logger
from config.azure_config import AzureOpenAIConfig
from generator.validated_generator import ValidatedEmailGenerator
from validators.formatting_validator import FormattingValidator
from validators.edge_case_validator import EdgeCaseValidator
from renderer.template_renderer import EmailTemplateRenderer
from sender.email_sender import GmailEmailSender

logger = get_logger("MainCLI")


def prompt_user_inputs():
    """
    #3 Collect user input in a conversational way
    """

    print("\nEmail Automation System")
    print("------------------------")

    message = input(
        "What is the email about?\n> "
    ).strip()

    recipient = input(
        "\nWho should receive this email?\n> "
    ).strip()

    choice = input(
        "\nDo you want to send the email now or just preview it?\n"
        "Type 'send' to send or 'preview' to preview only [preview]:\n> "
    ).strip().lower()

    dry_run = True
    if choice == "send":
        dry_run = False

    return message, recipient, dry_run


def run_email_pipeline(user_input: str, recipient_email: str, dry_run: bool):
    """
    #4 Runs the complete email automation pipeline
    """

    logger.info("Starting email automation pipeline")

    #5 Validate environment configuration
    AzureOpenAIConfig.validate()

    #6 Validate user input
    EdgeCaseValidator.validate_user_input(user_input)

    #7 Generate and validate email content
    generator = ValidatedEmailGenerator()
    email_data = generator.generate_validated_email(user_input)

    #8 Formatting validation
    FormattingValidator.validate_subject(email_data["subject"])
    FormattingValidator.validate_cta_url(email_data["cta"]["url"])

    #9 Edge case validation on generated content
    EdgeCaseValidator.validate_email_content(email_data)

    #10 Render plain-text email
    renderer = EmailTemplateRenderer()
    rendered_email = renderer.render(email_data)

    #11 Send or preview email
    if dry_run:
        logger.info("Preview mode enabled. Email not sent.")
    else:
        sender = GmailEmailSender()
        sender.send_email(
            to_email=recipient_email,
            subject=email_data["subject"],
            html_body=rendered_email
        )

    #12 Display final output
    print("\n" + rendered_email)

    logger.info("Email automation pipeline completed")


if __name__ == "__main__":
    """
    #13 Application entry point
    """

    user_message, recipient_email, dry_run_mode = prompt_user_inputs()

    run_email_pipeline(
        user_input=user_message,
        recipient_email=recipient_email,
        dry_run=dry_run_mode
    )
