"""Q1. String Reversal and Every 2nd Character."""


def string_transforms(text: str) -> tuple[str, str]:
    """Return the reversed string and every 2nd character of the input string."""
    reversed_str = text[::-1]
    every_second_char = text[::2]
    return reversed_str, every_second_char


if __name__ == "__main__":
    sample_text = "Programming"
    rev, second = string_transforms(sample_text)
    print(f"Original: {sample_text}")
    print(f"Reversed: {rev}")
    print(f"Every 2nd character: {second}")
