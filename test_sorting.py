import random
import unittest
from sorting import quick_sort, quick_sort_inplace, merge_sort


class TestSortingAlgorithms(unittest.TestCase):

    def setUp(self):
        self.test_cases = [
            [],
            [1],
            [2, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5],
            [-10, 0, 5, -2, 100, -50],
            [3.14, 1.41, 2.71, 0.57, 1.73],
            ["banana", "apple", "cherry", "date"],
        ]

    def test_quick_sort(self):
        for case in self.test_cases:
            with self.subTest(case=case):
                expected = sorted(case)
                result = quick_sort(case)
                self.assertEqual(result, expected)
                # Ensure original is not mutated
                if case:
                    self.assertIsNot(result, case)

    def test_quick_sort_reverse(self):
        for case in self.test_cases:
            with self.subTest(case=case):
                expected = sorted(case, reverse=True)
                self.assertEqual(quick_sort(case, reverse=True), expected)

    def test_quick_sort_inplace(self):
        for case in self.test_cases:
            with self.subTest(case=case):
                expected = sorted(case)
                arr_copy = list(case)
                result = quick_sort_inplace(arr_copy)
                self.assertEqual(result, expected)
                self.assertIs(result, arr_copy)

    def test_quick_sort_inplace_reverse(self):
        for case in self.test_cases:
            with self.subTest(case=case):
                expected = sorted(case, reverse=True)
                arr_copy = list(case)
                result = quick_sort_inplace(arr_copy, reverse=True)
                self.assertEqual(result, expected)

    def test_merge_sort(self):
        for case in self.test_cases:
            with self.subTest(case=case):
                expected = sorted(case)
                result = merge_sort(case)
                self.assertEqual(result, expected)
                if case:
                    self.assertIsNot(result, case)

    def test_merge_sort_reverse(self):
        for case in self.test_cases:
            with self.subTest(case=case):
                expected = sorted(case, reverse=True)
                self.assertEqual(merge_sort(case, reverse=True), expected)

    def test_large_random_array(self):
        random.seed(42)
        random_list = [random.randint(-1000, 1000) for _ in range(500)]
        expected = sorted(random_list)

        self.assertEqual(quick_sort(random_list), expected)
        self.assertEqual(merge_sort(random_list), expected)

        in_place_target = list(random_list)
        quick_sort_inplace(in_place_target)
        self.assertEqual(in_place_target, expected)


if __name__ == "__main__":
    unittest.main()
