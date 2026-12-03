"""Small text utilities for the pair-coding collaboration lab."""


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same backwards, ignoring case and non-letters."""
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


def title_case(text: str) -> str:
    """Capitalize the first letter of each word, keeping other letters as they are."""
    return " ".join(w[:1].upper() + w[1:] for w in text.split(" "))


if __name__ == "__main__":
    sample = "A man a plan a canal Panama"
    print(f"{sample!r}: {word_count(sample)} words, palindrome={is_palindrome(sample)}")
    print(title_case("hello pair coding world"))
