import json
import os
import boto3
from dotenv import load_dotenv

load_dotenv()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

AWS_REGION = os.getenv(
    "AWS_REGION",
    "us-east-1"
)

SECRET_NAME = os.getenv(
    "GEMINI_SECRET_NAME",
    "ai-agent/gemini-api-key"
)


def get_gemini_api_key():

    # Local development: use .env if explicitly configured
    local_key = os.getenv("GEMINI_API_KEY")

    if local_key:
        return local_key

    # Production: retrieve key through EKS Pod Identity
    try:
        client = boto3.client(
            "secretsmanager",
            region_name=AWS_REGION
        )

        response = client.get_secret_value(
            SecretId=SECRET_NAME
        )

        secret = response.get("SecretString")

        if not secret:
            raise ValueError(
                "Gemini secret is empty or unavailable."
            )
            try:
                secret_data = json.loads(secret)
                return secret_data["GEMINI_API_KEY"]
            except (json.JSONDecodeError, KeyError, TypeError):
                return secret


    except Exception as error:
        raise RuntimeError(
            f"Unable to retrieve Gemini API key from AWS Secrets Manager: {error}"
        ) from error


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LOG_DIR = os.path.join(BASE_DIR, "logs")
DATABASE_PATH = os.path.join(LOG_DIR, "task_history.db")

os.makedirs(LOG_DIR, exist_ok=True)
