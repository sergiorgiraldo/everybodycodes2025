# puzzle prompt: https://everybody.codes/event/2025/quests/4

import time
from math import ceil
from fractions import Fraction
from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 4

    _is_debugging = False

    def Parse(self, input, part):
        if part == 3:
            gears = []

            for line in input:
                if "|" in str(line):
                    parts = line.split("|")
                    gears.append((int(parts[0]), int(parts[1])))
                else:
                    gears.append((int(line), int(line)))
            
            return gears
        else:
            return input
            
    # if you have 2 gears, the number of rotations is inversely proportional to their number of teeth
    # r = a/b
    # if you have more, say a,b,c,d the intermediate does not affect:
    # r = a/b * b/c * c/d = a/d 
    def CalibrateFirstMill(self, input):
        gears = self.Parse(input, 1)

        return 2025 * gears[0] // gears[-1] #magic number from the puzzle

    # invert to get how many rotations the last gear makes for every rotation of the first gear 
    def CalibrateSecondMill(self, input):
        gears = self.Parse(input, 2)

        return ceil(10_000_000_000_000 * gears[-1] / gears[0]) #magic number from the puzzle

    # each gear connection has a rotation ratio of driving teeth / driven teeth
    # multiply all ratios, since paired gears share a shaft and rotate at the same speed
    def CalibrateLastMill(self, input):
        gears = self.Parse(input, 3)

        ratio = 1
        
        for i in range(len(gears) - 1):
            _, g1r2 = gears[i]
            g2r1, _ = gears[i + 1]

            ratio *= Fraction(g1r2, g2r1)
        
        target = 100 #magic number from the puzzle

        return int(target * ratio)
        
    def pt1(self, input):
        self.debug(input)

        return self.CalibrateFirstMill(input)

    def pt2(self, input):
        self.debug(input)

        return self.CalibrateSecondMill(input)

    def pt3(self, input):
        self.debug(input)

        return self.CalibrateLastMill(input)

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
    solution = Solution(1, to_int=True)
    solution.part_1()

    solution = Solution(2, to_int=True)
    solution.part_2()

    solution = Solution(3, to_int=False)
    solution.part_3()
