# Assessment 3.7: Sorting Algorithms

A Python program built in PyCharm that converts a full name into an array of unique letters (excluding names with symbols and discarding duplicate letters) and sorts it alphabetically using **Bubble Sort**[cite: 1].

---

## Requirements Covered
- Uses a **Full Name** to build the character array[cite: 1].
- Maintains two separate arrays: `unsorted_array` and `sorted_array`[cite: 1].
- Discards duplicate letters (case-insensitive)[cite: 1].
- Excludes any name segment that contains a symbol[cite: 1].

---

## Algorithm for the Sorting Process (Bubble Sort)

1. **Start** with the `full_name` input string.
2. **Split** `full_name` by spaces into individual name words.
3. **Filter & Deduplicate** to build `unsorted_array`:
   - For each word, check if all characters are alphabetic (`isalpha()`). If the word contains any symbol, skip it.
   - Convert each character in valid words to uppercase.
   - If the character is not already in `seen_letters`, add it to both `seen_letters` and `unsorted_array`; otherwise, discard it.
4. **Copy** `unsorted_array` into `sorted_array` so the original unsorted order is preserved.
5. **Sort** `sorted_array` using **Bubble Sort**:
   - Let $n$ be the length of `sorted_array`.
   - Loop `i` from `0` to `n - 2`:
     - Set `swapped = False`.
     - Loop `j` from `0` to `n - 2 - i`:
       - Compare `sorted_array[j]` and `sorted_array[j + 1]`.
       - If `sorted_array[j] > sorted_array[j + 1]`, swap the two elements and set `swapped = True`.
     - If `swapped` is still `False` after a full pass, stop early because the array is already sorted.
6. **Display** `full_name`, `unsorted_array`, and `sorted_array`.
7. **End**.

---

## How to Run in PyCharm
1. Open the project folder in **PyCharm**.
2. Open `main.py` and set `full_name` to your complete full name.
3. Run `main.py` (`Shift + F10` on Windows/Linux or `Ctrl + R` on macOS).

### Example Output
```text
Full Name:       RJ ZAMORA
Unsorted Array:  ['R', 'J', 'Z', 'A', 'M', 'O']
Sorted Array:    ['A', 'J', 'M', 'O', 'R', 'Z']