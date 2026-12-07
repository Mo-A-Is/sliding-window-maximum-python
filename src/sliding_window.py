"""Sliding-window algorithms.

All functions require 1 <= k <= len(nums). Output space is not counted as
auxiliary space in the complexity discussion.
"""
import heapq # First change
from typing import List, Sequence, Tuple


def _validate(nums: Sequence[int], k: int) -> None:
    if not nums:
        raise ValueError("nums must not be empty")
    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("k must be an integer")
    if k < 1 or k > len(nums):
        raise ValueError("k must satisfy 1 <= k <= len(nums)")


def max_sliding_window_brute(nums: Sequence[int], k: int) -> List[int]:
    """Return each window maximum by scanning each window. O(nk) time and O(k) auxiliary space."""
    _validate(nums, k)
    result = []
    for left in range(len(nums) - k + 1):
        result.append(max(nums[left:left + k]))
    return result


def max_sliding_window_heap(nums: Sequence[int], k: int) -> List[int]:
    """Return each window maximum using a max heap. O(nlogn) time and O(n) auxiliary space."""
    _validate(nums, k)
    candidates = [] # indices, values decrease from front to back
    result = []

    for i, value in enumerate(nums):

        # Add the current number and its index.
        heapq.heappush(candidates, (-value, i))
        # Remove numbers outside the current window.
        while candidates and candidates[0][1] <= i - k:
            heapq.heappop(candidates)


        # We gonna save the largest number when the window is complete.



        if i >= k - 1:
            result.append(-candidates[0][0])

    return result


def max_min_sliding_window_brute(
    nums: Sequence[int], k: int
) -> Tuple[List[int], List[int]]:
    """Return maximum and minimum using direct scans. O(nk) time and O(k) auxiliary space."""
    _validate(nums, k)
    maxima, minima = [], []
    for left in range(len(nums) - k + 1):
        window = nums[left:left + k]
        maxima.append(max(window))
        minima.append(min(window))
    return maxima, minima


def max_min_sliding_window_heaps(
    nums: Sequence[int], k: int
) -> Tuple[List[int], List[int]]:
    """Return maxima and minima using two heaps. O(nlogn) time and O(n) auxiliary space."""
    _validate(nums, k)
    max_heap = []  
    min_heap = []  
    maxima, minima = [], []

    for i, value in enumerate(nums):

        heapq.heappush(max_heap, (-value, i))
        heapq.heappush(min_heap, (value, i))
        # Expire indices outside the current window.
        while max_heap and max_heap[0][1]<= i - k:
            heapq.heappop(max_heap)
        while min_heap and min_heap[0][1] <= i - k:
            heapq.heappop(min_heap)

        # Saving the maximum and minimum

        if i >= k - 1:
            maxima.append(-max_heap[0][0])
            minima.append(min_heap[0][0])

    return maxima, minima
