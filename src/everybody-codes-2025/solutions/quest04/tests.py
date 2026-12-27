import unittest

from ..quest04.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                128,
                64,
                32,
                16,
                8
                ]
        self.assertEqual(solution.pt1(input), 32_400, "Oops")

        input = [
                102,
                75,
                50,
                35,
                13
                ]
        self.assertEqual(solution.pt1(input), 15_888, "Oops")

    def test_part2(self):
        input = [
                128,
                64,
                32,
                16,
                8
                ]
        self.assertEqual(solution.pt2(input), 625_000_000_000, "Oops")

        input = [
                102,
                75,
                50,
                35,
                13]
        self.assertEqual(solution.pt2(input), 1_274_509_803_922, "Oops")

    def test_part3(self):
        input = [
                "5",
                "7|21",
                "18|36",
                "27|27",
                "10|50",
                "10|50",
                "11"]
        self.assertEqual(solution.pt3(input), 6_818, "Oops")

        input = [
                "5",
                "5|10",
                "10|20",
                "5"
                ]
        self.assertEqual(solution.pt3(input), 400, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
