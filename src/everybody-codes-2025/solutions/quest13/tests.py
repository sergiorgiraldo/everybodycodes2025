import unittest

from ..quest13.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                72,
                58,
                47,
                61,
                67            
                ]
        self.assertEqual(solution.pt1(input), 67, "Oops")

    def test_part2(self):
        input = [
                "10-15",
                "12-13",
                "20-21",
                "19-23",
                "30-37"           
                ]
        self.assertEqual(solution.pt2(input), 30, "Oops")

    def test_part3(self):
        self.assertTrue(True, "No tests for part 3")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
