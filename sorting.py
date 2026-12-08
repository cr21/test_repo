"""
Sorting algorithms implementation: Quick Sort and Merge Sort.
"""

from typing import Any, List, TypeVar

T = TypeVar("T")


def quick_sort(arr: List[T], reverse: bool = False) -> List[T]:
    """
    Sorts an array using the Quick Sort algorithm (out-of-place).

    Time Complexity:
        - Best/Average Case: O(n log n)
        - Worst Case: O(n^2)
    Space Complexity: O(n)

    :param arr: List of comparable elements.
    :param reverse: If True, sort in descending order.
    :return: A new sorted list.
    """
    if len(arr) <= 1:
        return list(arr)

    pivot = arr[len(arr) // 2]
    if reverse:
        left = [x for x in arr if x > pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x < pivot]
    else:
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

    return quick_sort(left, reverse=reverse) + middle + quick_sort(right, reverse=reverse)


def quick_sort_inplace(arr: List[T], low: int = 0, high: int | None = None, reverse: bool = False) -> List[T]:
    """
    Sorts an array in-place using the Quick Sort algorithm.

    :param arr: List of comparable elements to be sorted in-place.
    :param low: Starting index of the partition.
    :param high: Ending index of the partition.
    :param reverse: If True, sort in descending order.
    :return: Reference to the sorted input list.
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        pi = _partition(arr, low, high, reverse=reverse)
        quick_sort_inplace(arr, low, pi - 1, reverse=reverse)
        quick_sort_inplace(arr, pi + 1, high, reverse=reverse)

    return arr


def _partition(arr: List[T], low: int, high: int, reverse: bool = False) -> int:
    """
    Partition helper for in-place quick sort using median-of-three pivot.
    """
    mid = (low + high) // 2
    # Median-of-three to avoid worst-case on sorted data
    candidates = [(arr[low], low), (arr[mid], mid), (arr[high], high)]
    candidates.sort(key=lambda x: x[0], reverse=reverse)
    median_idx = candidates[1][1]
    arr[median_idx], arr[high] = arr[high], arr[median_idx]

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        condition = (arr[j] >= pivot) if reverse else (arr[j] <= pivot)
        if condition:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def merge_sort(arr: List[T], reverse: bool = False) -> List[T]:
    """
    Sorts an array using the Merge Sort algorithm (divide and conquer).

    Time Complexity: O(n log n) in all cases.
    Space Complexity: O(n)

    :param arr: List of comparable elements.
    :param reverse: If True, sort in descending order.
    :return: A new sorted list.
    """
    if len(arr) <= 1:
        return list(arr)

    mid = len(arr) // 2
    left = merge_sort(arr[:mid], reverse=reverse)
    right = merge_sort(arr[mid:], reverse=reverse)

    return _merge(left, right, reverse=reverse)


def _merge(left: List[T], right: List[T], reverse: bool = False) -> List[T]:
    """
    Merges two sorted lists into one sorted list.
    """
    merged: List[T] = []
    i = j = 0

    while i < len(left) and j < len(right):
        condition = (left[i] >= right[j]) if reverse else (left[i] <= right[j])
        if condition:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
