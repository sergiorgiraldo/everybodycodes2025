import unittest

from ..quest07.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "Oronris,Urakris,Oroneth,Uraketh",
                "",
                "r > a,i,o",
                "i > p,w",
                "n > e,r",
                "o > n,m",
                "k > f,r",
                "a > k",
                "U > r",
                "e > t",
                "O > r",
                "t > h"            
                ]
        self.assertEqual(solution.pt1(input), "Oroneth", "Oops")

    def test_part2(self):
        input = [
                "Xanverax,Khargyth,Nexzeth,Helther,Braerex,Tirgryph,Kharverax",
                "",
                "r > v,e,a,g,y",
                "a > e,v,x,r",
                "e > r,x,v,t",
                "h > a,e,v",
                "g > r,y",
                "y > p,t",
                "i > v,r",
                "K > h",
                "v > e",
                "B > r",
                "t > h",
                "N > e",
                "p > h",
                "H > e",
                "l > t",
                "z > e",
                "X > a",
                "n > v",
                "x > z",
                "T > i"
                ]
        self.assertEqual(solution.pt2(input), 23, "Oops")

    def test_part3(self):
        input = [
                "Xaryt",
                "",
                "X > a,o",
                "a > r,t",
                "r > y,e,a",
                "h > a,e,v",
                "t > h",
                "v > e",
                "y > p,t"            
        ]
        self.assertEqual(solution.pt3(input), 25, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
