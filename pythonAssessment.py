import re
from collections import Counter


def _words(text: str) -> list[str]:
    return re.findall(r"[^\W_]+", text.casefold(), flags=re.UNICODE)


def count_specific_word(text: str, search_word: str) -> int:
    """Count whole-word, case-insensitive matches in the text."""
    words = _words(search_word)
    if len(words) != 1:
        return 0
    return _words(text).count(words[0])


def identify_most_common_word(text: str) -> str | None:
    """Return the most frequent word, or None when there are no words."""
    words = _words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text: str) -> float:
    """Return the average number of alphanumeric characters per word."""
    words = _words(text)
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)


def count_paragraphs(text: str) -> int:
    """Count non-empty text blocks separated by one or more blank lines."""
    if text == "":
        return 1
    paragraphs = re.split(r"\r?\n(?:[ \t]*\r?\n)+", text.strip())
    return sum(bool(paragraph.strip()) for paragraph in paragraphs)


def count_sentences(text: str) -> int:
    """Count sentence-ending groups of periods, exclamation marks, or question marks."""
    if text == "":
        return 1
    return len(re.findall(r"[.!?]+", text))


def main() -> None:
    article = input("Enter the news article: ")
    search_word = input("Enter the word to count: ")

    print(f"Occurrences of '{search_word}': {count_specific_word(article, search_word)}")
    print(f"Most common word: {identify_most_common_word(article)}")
    print(f"Average word length: {calculate_average_word_length(article)}")
    print(f"Paragraph count: {count_paragraphs(article)}")
    print(f"Sentence count: {count_sentences(article)}")


if __name__ == "__main__":
    main()
