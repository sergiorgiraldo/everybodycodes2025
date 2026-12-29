import unittest

from ..quest10.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "...SSS.......",
                ".S......S.SS.",
                "..S....S...S.",
                "..........SS.",
                "..SSSS...S...",
                ".....SS..S..S",
                "SS....D.S....",
                "S.S..S..S....",
                "....S.......S",
                ".SSS..SS.....",
                ".........S...",
                ".......S....S",
                "SS.....S..S.."            
                ]
        self.assertEqual(solution.pt1(input, 3), 27, "Oops")

    def test_part2(self):
        input = [
                "...SSS##.....",
                ".S#.##..S#SS.",
                "..S.##.S#..S.",
                ".#..#S##..SS.",
                "..SSSS.#.S.#.",
                ".##..SS.#S.#S",
                "SS##.#D.S.#..",
                "S.S..S..S###.",
                ".##.S#.#....S",
                ".SSS.#SS..##.",
                "..#.##...S##.",
                ".#...#.S#...S",
                "SS...#.S.#S.."            
                ]
        self.assertEqual(solution.pt2(input, 3), 27, "Oops")

    def test_part3(self):
        input = [
                "SSS",
                "..#",
                "#.#",
                "#D."            
            ]
        self.assertEqual(solution.pt3(input), 15, "Oops")

        input = [
            "..S..",
            ".....",
            "..#..",
            ".....",
            "..D.."
            ]
        self.assertEqual(solution.pt3(input), 44, "Oops")

        input = [
            "SSS.S",
            ".....",
            "#.#.#",
            ".#.#.",
            "#.D.#"
            ]
        self.assertEqual(solution.pt3(input), 13_033_988_838, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
