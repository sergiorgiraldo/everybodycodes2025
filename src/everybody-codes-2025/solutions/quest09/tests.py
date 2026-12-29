import unittest

from ..quest09.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            "1:CAAGCGCTAAGTTCGCTGGATGTGTGCCCGCG",
            "2:CTTGAATTGGGCCGTTTACCTGGTTTAACCAT",
            "3:CTAGCGCTGAGCTGGCTGCCTGGTTGACCGCG"
            ]
        self.assertEqual(solution.pt1(input), 414, "Oops")

    def test_part2(self):
        input = [
                "1:GCAGGCGAGTATGATACCCGGCTAGCCACCCC",
                "2:TCTCGCGAGGATATTACTGGGCCAGACCCCCC",
                "3:GGTGGAACATTCGAAAGTTGCATAGGGTGGTG",
                "4:GCTCGCGAGTATATTACCGAACCAGCCCCTCA",
                "5:GCAGCTTAGTATGACCGCCAAATCGCGACTCA",
                "6:AGTGGAACCTTGGATAGTCTCATATAGCGGCA",
                "7:GGCGTAATAATCGGATGCTGCAGAGGCTGCTG"           
                ]
        self.assertEqual(solution.pt2(input), 1245, "Oops")

    def test_part3(self):
        input = [
                "1:GCAGGCGAGTATGATACCCGGCTAGCCACCCC",
                "2:TCTCGCGAGGATATTACTGGGCCAGACCCCCC",
                "3:GGTGGAACATTCGAAAGTTGCATAGGGTGGTG",
                "4:GCTCGCGAGTATATTACCGAACCAGCCCCTCA",
                "5:GCAGCTTAGTATGACCGCCAAATCGCGACTCA",
                "6:AGTGGAACCTTGGATAGTCTCATATAGCGGCA",
                "7:GGCGTAATAATCGGATGCTGCAGAGGCTGCTG"
                ]
        self.assertEqual(solution.pt3(input), 12, "Oops")

        input = [
                "1:GCAGGCGAGTATGATACCCGGCTAGCCACCCC",
                "2:TCTCGCGAGGATATTACTGGGCCAGACCCCCC",
                "3:GGTGGAACATTCGAAAGTTGCATAGGGTGGTG",
                "4:GCTCGCGAGTATATTACCGAACCAGCCCCTCA",
                "5:GCAGCTTAGTATGACCGCCAAATCGCGACTCA",
                "6:AGTGGAACCTTGGATAGTCTCATATAGCGGCA",
                "7:GGCGTAATAATCGGATGCTGCAGAGGCTGCTG",
                "8:GGCGTAAAGTATGGATGCTGGCTAGGCACCCG"
                ]
        self.assertEqual(solution.pt3(input), 36, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
