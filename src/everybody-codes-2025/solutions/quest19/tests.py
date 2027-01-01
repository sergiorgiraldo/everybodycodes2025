import unittest

from ..quest19.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "7,7,2",
                "12,0,4",
                "15,5,3",
                "24,1,6",
                "28,5,5",
                "40,8,2"
                ]
        self.assertEqual(solution.pt1(input), 24, "Oops")

    def test_part2(self):
        input = [
                "7,7,2",
                "7,1,3",
                "12,0,4",
                "15,5,3",
                "24,1,6",
                "28,5,5",
                "40,3,3",
                "40,8,2"            
                ]
        self.assertEqual(solution.pt2(input), 22, "Oops")

    def test_part3(self):
        self.assertTrue(True, "No tests for part 3")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
