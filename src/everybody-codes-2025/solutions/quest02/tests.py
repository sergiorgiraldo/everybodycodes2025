import unittest

from ..quest02.solution import Solution

solution = Solution(1)


class Tests(unittest.TestCase):
    def test_part1(self):
        input = "A=[25,9]"
        self.assertEqual(solution.pt1(input), "[357,862]", "Oops")

    def test_part2(self):
        input = "A=[35300,-64910]"
        self.assertEqual(solution.pt2(input), 4076, "Oops")

    def test_part3(self):
        input = "A=[35300,-64910]"
        self.assertEqual(solution.pt3(input), 406_954, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
