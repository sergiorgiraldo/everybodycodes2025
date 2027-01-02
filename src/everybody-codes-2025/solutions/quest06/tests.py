import unittest

from ..quest06.solution import Solution

solution = Solution(1)


class Tests(unittest.TestCase):
    def test_part1(self):
        input = "ABabACacBCbca"
        self.assertEqual(solution.pt1(input), 5, "Oops")

    def test_part2(self):
        input = "ABabACacBCbca"
        self.assertEqual(solution.pt2(input), 11, "Oops")

    def test_part3(self):
        input = "AABCBABCABCabcabcABCCBAACBCa"
        self.assertEqual(solution.pt3(input, 1, 10), 34, "Oops")

        input = "AABCBABCABCabcabcABCCBAACBCa"
        self.assertEqual(solution.pt3(input, 2, 10), 72, "Oops")

        input = "AABCBABCABCabcabcABCCBAACBCa"
        self.assertEqual(solution.pt3(input), 3442321, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
