"""Sliding-window algorithms.

All functions require 1 <= k <= len(nums). Output space is not counted as
auxiliary space in the complexity discussion.
"""

from collections import deque
from typing import List, Sequence, Tuple


def _validate(nums: Sequence[int], k: int) -> None:
    if not nums:
        raise ValueError("nums must not be empty")
    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("k must be an integer")
    if k < 1 or k > len(nums):
        raise ValueError("k must satisfy 1 <= k <= len(nums)")


def max_sliding_window_brute(nums: Sequence[int], k: int) -> List[int]:
    """Return each window maximum by scanning each window. O(nk) time."""
    _validate(nums, k)
    result = []
    for left in range(len(nums) - k + 1):
        result.append(max(nums[left:left + k]))
    return result


def max_sliding_window_deque(nums: Sequence[int], k: int) -> List[int]:
    """Return each window maximum using a monotonic decreasing deque. O(n)."""
    _validate(nums, k)
    candidates = deque()  # indices, values decrease from front to back
    result = []

    for i, value in enumerate(nums):
        # Remove indices that have fallen outside the current window.
        while candidates and candidates[0] <= i - k:
            candidates.popleft()

        # A newer value >= an older value dominates the older candidate.
        while candidates and nums[candidates[-1]] <= value:
            candidates.pop()

        candidates.append(i)

        if i >= k - 1:
            result.append(nums[candidates[0]])

    return result


def max_min_sliding_window_brute(
    nums: Sequence[int], k: int
) -> Tuple[List[int], List[int]]:
    """Return (window_maxima, window_minima) using direct scans. O(nk)."""
    _validate(nums, k)
    maxima, minima = [], []
    for left in range(len(nums) - k + 1):
        window = nums[left:left + k]
        maxima.append(max(window))
        minima.append(min(window))
    return maxima, minima


def max_min_sliding_window_deques(
    nums: Sequence[int], k: int
) -> Tuple[List[int], List[int]]:
    """Return maxima and minima using two monotonic deques. O(n)."""
    _validate(nums, k)
    max_candidates = deque()  # values decrease from front to back
    min_candidates = deque()  # values increase from front to back
    maxima, minima = [], []

    for i, value in enumerate(nums):
        # Expire indices outside the current window.
        while max_candidates and max_candidates[0] <= i - k:
            max_candidates.popleft()
        while min_candidates and min_candidates[0] <= i - k:
            min_candidates.popleft()

        # Keep only useful candidates for the maximum.
        while max_candidates and nums[max_candidates[-1]] <= value:
            max_candidates.pop()
        max_candidates.append(i)

        # Keep only useful candidates for the minimum.
        while min_candidates and nums[min_candidates[-1]] >= value:
            min_candidates.pop()
        min_candidates.append(i)

        if i >= k - 1:
            maxima.append(nums[max_candidates[0]])
            minima.append(nums[min_candidates[0]])

    return maxima, minima
