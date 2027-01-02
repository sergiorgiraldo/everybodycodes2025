import unittest

from ..quest16.solution import Solution

solution = Solution(1)


class Tests(unittest.TestCase):
    def test_part1(self):
        input = "1,2,3,5,9"
        self.assertEqual(solution.pt1(input), 193, "Oops")

    def test_part2(self):
        input = "1,2,2,2,2,3,1,2,3,3,1,3,1,2,3,2,1,4,1,3,2,2,1,3,2,2"
        self.assertEqual(solution.pt2(input), 270, "Oops")

    def test_part3(self):
        input = "1,2,2,2,2,3,1,2,3,3,1,3,1,2,3,2,1,4,1,3,2,2,1,3,2,2"
        self.assertEqual(solution.pt3(input), 94_439_495_762_954, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
