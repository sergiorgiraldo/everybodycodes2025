import unittest

from ..quest12.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "989601",
                "857782",
                "746543",
                "766789"            
                ]
        self.assertEqual(solution.pt1(input), 16, "Oops")

    def test_part2(self):
        input = [
                "9589233445",
                "9679121695",
                "8469121876",
                "8352919876",
                "7342914327",
                "7234193437",
                "6789193538",
                "6781219648",
                "5691219769",
                "5443329859"            
                ]
        self.assertEqual(solution.pt2(input), 58, "Oops")

    def test_part3(self):
        input = [
                "41951111131882511179",
                "32112222211518122215",
                "31223333322115122219",
                "31234444432147511128",
                "91223333322176121892",
                "61112222211166431583",
                "14661111166111111746",
                "11111119142122222177",
                "41222118881233333219",
                "71222127839122222196",
                "56111126279711111517"            
                ]
        self.assertEqual(solution.pt3(input), 136, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
