"""Q3. Character Frequency Counter."""


def char_frequency(text: str) -> dict[str, int]:
    """Count the frequency of each character in a string using a dictionary."""
    freq: dict[str, int] = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


if __name__ == "__main__":
    sample = "hello ai"
    print(f"Character frequencies for '{sample}':", char_frequency(sample))
