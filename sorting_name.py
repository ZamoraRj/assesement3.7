# Assessment 3.7: Sorting Algorithms (PyCharm)


def get_unsorted_array(full_name: str) -> list[str]:
    """Build the unsorted letter array from full_name.

    - Excludes any name/word that contains a symbol (non-letter).
    - Discards duplicate letters (case-insensitive).
    """
    unsorted_array: list[str] = []
    seen_letters: set[str] = set()

    for name in full_name.split():
        # Skip any name containing symbols (e.g., '.', '-', '@', numbers)
        if not name.isalpha():
            continue

        for letter in name.upper():
            if letter not in seen_letters:
                seen_letters.add(letter)
                unsorted_array.append(letter)

    return unsorted_array


def sort_array_bubble_sort(unsorted_array: list[str]) -> list[str]:
    """Sort letters alphabetically using Bubble Sort without modifying unsorted_array."""
    sorted_array = unsorted_array.copy()
    n = len(sorted_array)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_array[j] > sorted_array[j + 1]:
                sorted_array[j], sorted_array[j + 1] = sorted_array[j + 1], sorted_array[j]
                swapped = True
        if not swapped:
            break

    return sorted_array


def main() -> None:
    # Replace with your complete full name
    full_name = "RJ ZAMORA"

    unsorted_array = get_unsorted_array(full_name)
    sorted_array = sort_array_bubble_sort(unsorted_array)

    print("Full Name:      ", full_name)
    print("Unsorted Array: ", unsorted_array)
    print("Sorted Array:   ", sorted_array)


if __name__ == "__main__":
    main()