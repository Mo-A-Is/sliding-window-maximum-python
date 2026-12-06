import random
import unittest

from src.sliding_window import (
    max_min_sliding_window_brute,
    max_min_sliding_window_heaps,
    max_sliding_window_brute,
    max_sliding_window_heap,
)


class SlidingWindowTests(unittest.TestCase):
    def test_standard_example(self):
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        self.assertEqual(
            max_sliding_window_brute(nums, 3), 
            [3, 3, 5, 5, 6, 7]
        )
        self.assertEqual(
            max_sliding_window_heap(nums, 3), 
            [3, 3, 5, 5, 6, 7]
        )

    def test_single_element_windows(self):
        nums = [4, -2, 9]
        self.assertEqual(max_sliding_window_heap(nums, 1), nums)

    def test_window_is_entire_array(self):
        self.assertEqual(
            max_sliding_window_heap([2, 8, 1], 3), 
            [8]
        )

    def test_increasing_and_decreasing(self):
        self.assertEqual(
            max_sliding_window_heap([1, 2, 3, 4], 2), 
            [2, 3, 4]
        )
        self.assertEqual(
            max_sliding_window_heap([4, 3, 2, 1], 2), 
            [4, 3, 2]
        )

    def test_duplicates_and_negative_values(self):
        nums = [-5, -5, -8, -1, -1, -9]
        self.assertEqual(
            max_sliding_window_heap(nums, 3),
            max_sliding_window_brute(nums, 3),
        )

    def test_original_twist(self):
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        expected = (
            [3, 3, 5, 5, 6, 7], 
            [-1, -3, -3, -3, 3, 3]
        )
        self.assertEqual(
            max_min_sliding_window_brute(nums, 3),
            expected
        )
        self.assertEqual(
            max_min_sliding_window_heaps(nums, 3), 
            expected
        )

    def test_deterministic_randomized_comparison(self):
        rng = random.Random(22000)
        for n in range(1, 35):
            for _ in range(15):
                nums = [rng.randint(-20, 20) for _ in range(n)]
                for k in range(1, n + 1):
                    self.assertEqual(
                        max_sliding_window_heap(nums, k),
                        max_sliding_window_brute(nums, k),
                    )
                    self.assertEqual(
                        max_min_sliding_window_heaps(nums, k),
                        max_min_sliding_window_brute(nums, k),
                    )

    def test_invalid_window_sizes(self):
        for nums, k in [([], 1), ([1, 2], 0), ([1, 2], 3), ([1], -1)]:
            with self.subTest(nums=nums, k=k):
                with self.assertRaises(ValueError):
                    max_sliding_window_heap(nums, k)
        with self.assertRaises(ValueError):
            max_sliding_window_heap([1, 2], 1.5)


if __name__ == "__main__":
    unittest.main()
