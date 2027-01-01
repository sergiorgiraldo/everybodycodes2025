import unittest

from ..quest18.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            "Plant 1 with thickness 1:",
            "- free branch with thickness 1",
            "",
            "Plant 2 with thickness 1:",
            "- free branch with thickness 1",
            "",
            "Plant 3 with thickness 1:",
            "- free branch with thickness 1",
            "",
            "Plant 4 with thickness 17:",
            "- branch to Plant 1 with thickness 15",
            "- branch to Plant 2 with thickness 3",
            "",
            "Plant 5 with thickness 24:",
            "- branch to Plant 2 with thickness 11",
            "- branch to Plant 3 with thickness 13",
            "",
            "Plant 6 with thickness 15:",
            "- branch to Plant 3 with thickness 14",
            "",
            "Plant 7 with thickness 10:",
            "- branch to Plant 4 with thickness 15",
            "- branch to Plant 5 with thickness 21",
            "- branch to Plant 6 with thickness 34"
            ]
        self.assertEqual(solution.pt1(input), 774, "Oops")

    def test_part2(self):
        input = [
                "Plant 1 with thickness 1:",
                "- free branch with thickness 1",
                "",
                "Plant 2 with thickness 1:",
                "- free branch with thickness 1",
                "",
                "Plant 3 with thickness 1:",
                "- free branch with thickness 1",
                "",
                "Plant 4 with thickness 10:",
                "- branch to Plant 1 with thickness -25",
                "- branch to Plant 2 with thickness 17",
                "- branch to Plant 3 with thickness 12",
                "",
                "Plant 5 with thickness 14:",
                "- branch to Plant 1 with thickness 14",
                "- branch to Plant 2 with thickness -26",
                "- branch to Plant 3 with thickness 15",
                "",
                "Plant 6 with thickness 150:",
                "- branch to Plant 4 with thickness 5",
                "- branch to Plant 5 with thickness 6",
                "",
                "",
                "1 0 1",
                "0 0 1",
                "0 1 1",                
                ]
        self.assertEqual(solution.pt2(input), 324, "Oops")

    def test_part3(self):
        input = [
                "Plant 1 with thickness 1:",
                "- free branch with thickness 1",
                "",
                "Plant 2 with thickness 1:",
                "- free branch with thickness 1",
                "",
                "Plant 3 with thickness 1:",
                "- free branch with thickness 1",
                "",
                "Plant 4 with thickness 1:",
                "- free branch with thickness 1",
                "",
                "Plant 5 with thickness 8:",
                "- branch to Plant 1 with thickness -8",
                "- branch to Plant 2 with thickness 11",
                "- branch to Plant 3 with thickness 13",
                "- branch to Plant 4 with thickness -7",
                "",
                "Plant 6 with thickness 7:",
                "- branch to Plant 1 with thickness 14",
                "- branch to Plant 2 with thickness -9",
                "- branch to Plant 3 with thickness 12",
                "- branch to Plant 4 with thickness 9",
                "",
                "Plant 7 with thickness 23:",
                "- branch to Plant 5 with thickness 17",
                "- branch to Plant 6 with thickness 18",
                "",
                "",
                "0 1 0 0",
                "0 1 0 1",
                "0 1 1 1",
                "1 1 0 1"
                ]
        self.assertEqual(solution.pt3(input), 946, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
