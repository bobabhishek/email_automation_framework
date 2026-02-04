import os
from dotenv import load_dotenv
from logging_config.logger import get_logger

#1 Load environment variables from .env file
load_dotenv()

logger = get_logger("AzureConfig")


class AzureOpenAIConfig:
    """
    #2 Centralized Azure OpenAI configuration
    """

    API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
    ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")

    @classmethod
    def validate(cls) -> dict:
        """
        #3 Validate required Azure OpenAI environment variables
        """

        logger.info("Validating Azure OpenAI configuration")

        missing = []

        if not cls.API_KEY:
            missing.append("AZURE_OPENAI_API_KEY")
        if not cls.ENDPOINT:
            missing.append("AZURE_OPENAI_ENDPOINT")
        if not cls.DEPLOYMENT:
            missing.append("AZURE_OPENAI_DEPLOYMENT")
        if not cls.API_VERSION:
            missing.append("AZURE_OPENAI_API_VERSION")

        if missing:
            logger.error(f"Missing environment variables: {missing}")
            raise EnvironmentError(f"Missing environment variables: {missing}")

        logger.info("Azure OpenAI configuration validated successfully")

        return {
            "endpoint": cls.ENDPOINT,
            "deployment": cls.DEPLOYMENT,
            "api_version": cls.API_VERSION
        }
