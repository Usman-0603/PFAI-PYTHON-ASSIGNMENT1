"""Q7. Second Largest Number Without Sorting."""


def second_largest(numbers: list[float]) -> float:
    """Return the second largest distinct number in a list without sorting."""
    if len(numbers) < 2:
        raise ValueError("List must contain at least two numbers.")

    largest = float("-inf")
    second = float("-inf")

    for num in numbers:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num

    if second == float("-inf"):
        raise ValueError("List must contain at least two distinct numbers.")

    return second


if __name__ == "__main__":
    test_numbers = [12, 45, 7, 45, 34, 23]
    print("Numbers:", test_numbers)
    print("Second largest:", second_largest(test_numbers))
