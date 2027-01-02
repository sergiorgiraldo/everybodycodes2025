import unittest

from ..quest20.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "T#TTT###T##",
                ".##TT#TT##.",
                "..T###T#T..",
                "...##TT#...",
                "....T##....",
                ".....#....."
                ]
        self.assertEqual(solution.pt1(input), 7, "Oops")

    def test_part2(self):
        input = [
                "TTTTTTTTTTTTTTTTT",
                ".TTTT#T#T#TTTTTT.",
                "..TT#TTTETT#TTT..",
                "...TT#T#TTT#TT...",
                "....TTT#T#TTT....",
                ".....TTTTTT#.....",
                "......TT#TT......",
                ".......#TT.......",
                "........S........"
                ]
        self.assertEqual(solution.pt2(input), 32, "Oops")

    def test_part3(self):
        input = [
                "T####T#TTT##T##T#T#",
                ".T#####TTTT##TTT##.",
                "..TTTT#T###TTTT#T..",
                "...T#TTT#ETTTT##...",
                "....#TT##T#T##T....",
                ".....#TT####T#.....",
                "......T#TT#T#......",
                ".......T#TTT.......",
                "........TT#........",
                ".........S........."
                ]
        self.assertEqual(solution.pt3(input), 23, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
