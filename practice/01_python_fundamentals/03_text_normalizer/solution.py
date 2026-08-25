"""Text normalizer."""


def normalize_title(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    else:
        return " ".join(text.split()).title()