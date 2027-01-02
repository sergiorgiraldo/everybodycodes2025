import unittest

from ..quest03.solution import Solution

solution = Solution(1)


class Tests(unittest.TestCase):
    def test_part1(self):
        input = "10,5,1,10,3,8,5,2,2"
        self.assertEqual(solution.pt1(input), 29, "Oops")

    def test_part2(self):
        input = "4,51,13,64,57,51,82,57,16,88,89,48,32,49,49,2,84,65,49,43,9,13,2,3,75,72,63,48,61,14,40,77"
        self.assertEqual(solution.pt2(input), 781, "Oops")

    def test_part3(self):
        input = "4,51,13,64,57,51,82,57,16,88,89,48,32,49,49,2,84,65,49,43,9,13,2,3,75,72,63,48,61,14,40,77"
        self.assertEqual(solution.pt3(input), 3, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
