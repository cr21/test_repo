# Sorting Algorithms in Python

This repository contains implementations of **Quick Sort** and **Merge Sort** algorithms in Python with unit tests.

## Algorithms Implemented

### 1. Quick Sort (`sorting.py`)
- **`quick_sort(arr, reverse=False)`**: Returns a new sorted list using a divide-and-conquer approach.
- **`quick_sort_inplace(arr, reverse=False)`**: In-place Quick Sort implementation using median-of-three pivot selection to prevent worst-case $O(n^2)$ behavior on already sorted input.
- **Time Complexity**:
  - Best & Average: $O(n \log n)$
  - Worst: $O(n^2)$
- **Space Complexity**:
  - Out-of-place: $O(n)$
  - In-place: $O(\log n)$ auxiliary recursion stack

### 2. Merge Sort (`sorting.py`)
- **`merge_sort(arr, reverse=False)`**: Stable sorting algorithm using standard divide-and-conquer recursion and merging.
- **Time Complexity**: $O(n \log n)$ in all cases (best, average, worst).
- **Space Complexity**: $O(n)$

## Usage Example

```python
from sorting import quick_sort, merge_sort, quick_sort_inplace

data = [34, 7, 23, 32, 5, 62]

# Quick Sort (returns a new list)
sorted_qs = quick_sort(data)
print("Quick Sort:", sorted_qs)

# Quick Sort descending
sorted_desc = quick_sort(data, reverse=True)
print("Quick Sort Descending:", sorted_desc)

# Merge Sort (returns a new list)
sorted_ms = merge_sort(data)
print("Merge Sort:", sorted_ms)

# In-place Quick Sort
arr = [9, 3, 7, 1, 5]
quick_sort_inplace(arr)
print("In-place Quick Sort:", arr)
```

## Running Tests

Run the test suite with:

```bash
python test_sorting.py
```
