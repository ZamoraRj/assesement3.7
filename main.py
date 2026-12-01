# Assessment 3.7: Sorting Algorithms


def get_unsorted_array(full_name: str) -> list[str]:
    """Create an array of unique letters from full_name, excluding names with symbols."""
    unsorted_array: list[str] = []
    seen_letters: set[str] = set()

    for name in full_name.split():
        # Exclude any name that contains a symbol or non-letter character
        if not name.isalpha():
            continue

        for letter in name.upper():
            if letter not in seen_letters:
                seen_letters.add(letter)
                unsorted_array.append(letter)

    return unsorted_array


def bubble_sort(unsorted_array: list[str]) -> list[str]:
    """Sort the letter array in ascending alphabetical order using Bubble Sort."""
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
    sorted_array = bubble_sort(unsorted_array)

    print("Full Name:      ", full_name)
    print("Unsorted Array: ", unsorted_array)
    print("Sorted Array:   ", sorted_array)


if __name__ == "__main__":
    main()