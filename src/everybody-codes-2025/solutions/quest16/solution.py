# puzzle prompt: https://everybody.codes/event/2025/quests/16

import time
from math import prod, lcm

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2025
    _quest = 16

    _is_debugging = False

    def BuildWall(self, input):
        patterns = list(map(int, input.split(",")))

        sum = 0 

        for pattern in patterns:
            sum += 90 // pattern #magic number from the puzzle

        return sum

    def GetSpell(self, input):
        wall = list(map(int, input.split(",")))

        spell = []

        for i in range(len(wall)):
            count = wall[i]

            if count > 0:
                n = i + 1
                spell.extend([n] * count)

                for j in range(i, len(wall), n):
                    wall[j] -= count        

        return spell, prod(spell)

    # i tried with lcm, easy go-to in this type of problem but the spell have high numbers so lcm is huuuuge
    # moved to binary-search
    def GetWallSize(self, input):
        spell = self.GetSpell(input)[0]
        # print(spell)        
        # [1, 2, 4, 8, 10, 33, 38, 65, 73, 102, 123, 141, 166, 186, 190, 193, 215, 
        # 222, 244, 268, 273, 302, 318, 329, 353, 461, 601, 733, 887, 953]
        
        available = 202520252025000 #magic number from the puzzle

        #cycle = lcm(*spell)
        #print(cycle)
        # 8547079587795833609986323531384815375160644760
        
        # blocks_per_cycle = sum(cycle // n for n in spell)

        # full_cycles, remaining = divmod(available, blocks_per_cycle)

        # wall_length = full_cycles * cycle

        # for col in range(1, cycle + 1):
        #     blocks_needed = sum(col % n == 0 for n in spell)

        #     if remaining < blocks_needed:
        #         break

        #     remaining -= blocks_needed
        #     wall_length += 1

        # return wall_length

        left = 0
        right = available

        while left < right:
            mid = (left + right + 1) // 2

            blocks_needed = sum(mid // n for n in spell) #same formula from pt 1

            if blocks_needed <= available:
                left = mid
            else:
                right = mid - 1

        return left

    def pt1(self, input):
        self.debug(input)

        return self.BuildWall(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetSpell(input)[1]

    def pt3(self, input):
        self.debug(input)

        return self.GetWallSize(input)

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
