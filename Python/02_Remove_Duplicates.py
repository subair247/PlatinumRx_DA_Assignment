def remove_duplicates(input_string):
    """Removes duplicates while maintaining original order."""
    unique_chars = ""
    for char in input_string:
        if char not in unique_chars:
            unique_chars += char
    return unique_chars

test_str = "success"
print(f"Original: {test_str} | Unique: {remove_duplicates(test_str)}")