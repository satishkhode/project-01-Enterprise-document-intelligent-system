"""Validate local configuration without starting the server."""

from .config import Settings


def main():
    try:
        settings = Settings.from_env()
    except ValueError as error:
        raise SystemExit(f"Configuration error: {error}") from None
    print(
        f"Local settings passed validation. Chat={settings.chat_provider}, "
        f"analysis={settings.llm_provider}, embeddings={settings.embedding_provider}. "
        "Provider access was not tested."
    )


if __name__ == "__main__":
    main()
