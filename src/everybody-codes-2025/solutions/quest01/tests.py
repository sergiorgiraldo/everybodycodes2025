import unittest

from ..quest01.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "Vyrdax,Drakzyph,Fyrryn,Elarzris",
                "",
                "R3,L2,R3,L1"
                ]
        self.assertEqual(solution.pt1(input), "Fyrryn", "Oops")

    def test_part2(self):
        input = [
                "Vyrdax,Drakzyph,Fyrryn,Elarzris",
                "",
                "R3,L2,R3,L1"            
                ]
        self.assertEqual(solution.pt2(input), "Elarzris", "Oops")

    def test_part3(self):
        input = [
                "Vyrdax,Drakzyph,Fyrryn,Elarzris",
                "",
                "R3,L2,R3,L3"
                ]
        self.assertEqual(solution.pt3(input), "Drakzyph", "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
