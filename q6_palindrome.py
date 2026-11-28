"""Q6. Palindrome Check Using Slicing."""


def is_palindrome(text: str) -> bool:
    """Check whether a string is a palindrome using slicing (case-insensitive)."""
    normalized = text.lower()
    return normalized == normalized[::-1]


if __name__ == "__main__":
    for word in ["madam", "Racecar", "python"]:
        print(f"{word!r} -> {is_palindrome(word)}")
