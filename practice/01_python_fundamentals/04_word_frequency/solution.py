"""Word frequency."""


def word_frequency(text: str) -> dict[str, int]:
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    word_count = {}
    for word in text.lower().split():
        word_count[word] = word_count.get(word, 0) + 1

    return word_count
