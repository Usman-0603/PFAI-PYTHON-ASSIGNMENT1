"""Q4. Two Lists to Dictionary Using zip()."""


def lists_to_dict(keys: list, values: list) -> dict:
    """Combine two lists into a dictionary using zip()."""
    return dict(zip(keys, values))


if __name__ == "__main__":
    keys_list = ["name", "course", "semester"]
    values_list = ["Usman", "AI 271", 3]
    print("Resulting dictionary:", lists_to_dict(keys_list, values_list))
