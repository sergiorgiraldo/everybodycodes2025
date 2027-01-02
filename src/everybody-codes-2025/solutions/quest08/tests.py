import unittest

from ..quest08.solution import Solution

solution = Solution(1)


class Tests(unittest.TestCase):
    def test_part1(self):
        input = "1,5,2,6,8,4,1,7,3"
        self.assertEqual(solution.pt1(input, 8), 4, "Oops")

    def test_part2(self):
        input = "1,5,2,6,8,4,1,7,3,5,7,8,2"
        self.assertEqual(solution.pt2(input), 21, "Oops")

    def test_part3(self):
        input = "1,5,2,6,8,4,1,7,3,6"
        self.assertEqual(solution.pt3(input), 7, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
