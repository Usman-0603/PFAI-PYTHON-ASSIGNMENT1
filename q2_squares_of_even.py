"""Q2. Squares of Even Numbers (List Comprehension)."""


def squares_of_even(numbers: list[int]) -> list[int]:
    """Return squares of even numbers using list comprehension."""
    return [n ** 2 for n in numbers if n % 2 == 0]


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7, 8]
    print("Input list:", nums)
    print("Squares of even numbers:", squares_of_even(nums))
