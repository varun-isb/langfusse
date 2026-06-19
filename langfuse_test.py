import os
from dotenv import load_dotenv
from langfuse import Langfuse


def main():
    load_dotenv()
    secret_key = os.getenv("LANGFUSE_SECRET_KEY")
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    base_url = os.getenv("LANGFUSE_BASE_URL")

    if not secret_key:
        raise ValueError("Missing LANGFUSE_SECRET_KEY in .env")
    if not public_key:
        raise ValueError("Missing LANGFUSE_PUBLIC_KEY in .env")
    if not base_url:
        raise ValueError("Missing LANGFUSE_BASE_URL in .env")

    client = Langfuse(
        public_key=public_key,
        secret_key=secret_key,
        base_url=base_url,
    )

    print("Langfuse client initialized.")
    print("Creating a test span and event...")

    with client.start_as_current_observation(
        name="simple-python-test",
        as_type="span",
        input={"message": "Started Langfuse logging demo"},
    ):
        client.create_event(
            name="test-log",
            input={"text": "Testing Langfuse logging from Python"},
            output={"status": "ok"},
            metadata={"source": "langfuse_test.py"},
        )

    client.flush()
    print("Trace and event sent. Check the Langfuse dashboard.")


if __name__ == "__main__":
    main()
