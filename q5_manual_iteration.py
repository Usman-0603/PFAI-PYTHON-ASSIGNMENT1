"""Q5. Manual Iteration with iter(), next(), and StopIteration Handling."""


def iterate_manually(items: list) -> None:
    """Iterate through a list using iter() and next(), handling StopIteration."""
    iterator = iter(items)

    while True:
        try:
            element = next(iterator)
            print(element)
        except StopIteration:
            print("StopIteration caught: Reached the end of the list.")
            break


if __name__ == "__main__":
    sample_items = ["Python", "C++", "Git", "GitHub"]
    iterate_manually(sample_items)
