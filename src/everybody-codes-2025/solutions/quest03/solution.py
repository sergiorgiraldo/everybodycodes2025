# puzzle prompt: https://everybody.codes/event/2025/quests/3

import time
from collections import Counter

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2025
    _quest = 3

    _is_debugging = False

    def Parse(self, input):
        return list(map(int, input.split(",")))

    def PackRussianDoll(self, input):
        crates = self.Parse(input)

        return sum(set(crates))

    def PackMushroom(self, input):
        crates = self.Parse(input)

        crates = sorted(set(crates))
        
        return sum(crates[:20]) #magic number from the puzzle

    # i thought about doing permutations but ... 
    # since two crates of the same size cannot fit inside each other, each duplicate requires a separate set
    # and crates of different sizes can always be nested
    def PackEverything(self, input):
        crates = self.Parse(input)

        return max(Counter(crates).values())
        
    def pt1(self, input):
        self.debug(input)

        return self.PackRussianDoll(input)

    def pt2(self, input):
        self.debug(input)

        return self.PackMushroom(input)

    def pt3(self, input):
        self.debug(input)

        return self.PackEverything(input)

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
