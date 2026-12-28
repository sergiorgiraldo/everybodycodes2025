# puzzle prompt: https://everybody.codes/event/2025/quests/8

import time

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2025
    _quest = 8

    _is_debugging = False

    def Parse(self, input):
        return list(map(int, input.split(",")))

    def ThreadString(self, input, nails):
        sequence = self.Parse(input)

        return sum(
            abs(a - b) == nails // 2
            for a, b in zip(sequence, sequence[1:])
        )

    def Intersects(self, a, b, c, d):
        # shared endpoints are not knots
        if len({a, b, c, d}) < 4:
            return False

        if a > b:
            a, b = b, a

        # exactly one endpoint of the second segment must lie between a and b
        return (a < c < b) != (a < d < b)

    #number of nails does not affect the intersection test directly
    def TieKnots(self, input):
        sequence = self.Parse(input)

        segments = list(zip(sequence, sequence[1:]))

        knots = 0

        for i, (a, b) in enumerate(segments):
            for c, d in segments[:i]:
                if self.Intersects(a, b, c, d):
                    knots += 1

        return knots

    #slow but not an absurd, 30 secs
    def ActivateSpell(self, input):
        sequence = self.Parse(input)
        
        segments = list(zip(sequence, sequence[1:]))

        nails = 256 #magic number from the puzzle
        best = 0

        for a in range(1, nails + 1):
            for b in range(a + 1, nails + 1):
                cuts = 0

                for c, d in segments:
                    if self.Intersects(a, b, c, d):
                        cuts += 1

                    # Sword overlaps an existing thread
                    elif {a, b} == {c, d}:
                        cuts += 1

                best = max(best, cuts)

        return best

    def pt1(self, input, nails=32):
        self.debug(input)

        return self.ThreadString(input, nails)

    def pt2(self, input):
        self.debug(input)

        return self.TieKnots(input)

    def pt3(self, input):
        self.debug(input)

        return self.ActivateSpell(input)

    def part_1(self):
        start_time = time.time()

        res = self.pt1(self.input)

        end_time = time.time()

        self.solve("1", res, (end_time - start_time))

    def part_2(self):
        start_time = time.time()

        res = self.pt2(self.input)

        end_time = time.time()

        self.solve("2", res, (end_time - start_time))

    def part_3(self):
        start_time = time.time()

        res = self.pt3(self.input)

        end_time = time.time()

        self.solve("3", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    solution = Solution(2)
    solution.part_2()

    solution = Solution(3)
    solution.part_3()
