# puzzle prompt: https://everybody.codes/event/2025/quests/11

import time
from itertools import count

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 11

    _is_debugging = False

    def Phase1(self, ducks):
        changed = False
        for i in range(len(ducks) - 1):
            if ducks[i] > ducks[i + 1]:
                ducks[i + 1] += 1
                ducks[i] -= 1
                changed = True

        return changed


    def Phase2(self, ducks):
        changed = False
        for i in range(len(ducks) - 1):
            if ducks[i] < ducks[i + 1]:
                ducks[i + 1] -= 1
                ducks[i] += 1
                changed = True

        return changed

    def GetChecksum(self, columns):
        return sum(col * ducks for col, ducks in enumerate(columns, 1))

    def MoveDucks(self, input):
        phase = True

        for _ in range(10):
            if phase:
                phase = self.Phase1(input)
            if not phase:
                self.Phase2(input)

        return self. GetChecksum(input)

    def SimulateBalancingFlock(self, input):
        for n in count():
            if not self.Phase1(input):
                return n + self.BalanceFlock(input)

    # Since the total number of ducks is divisible by the number of columns, the target number of ducks per column is:
    # (assuming strictly ascending)
    # > target = sum(input) // len(input)
    # > difference = abs(ducks - target)
    # > total_imbalance = sum(abs(ducks - target) for duck in input)
    #
    # Because the total number of ducks remains constant, the total surplus must equal the total deficit.
    # > total_imbalance = total_surplus + total_deficit
    # > total_surplus = total_deficit
    # > total_imbalance = 2 * total_surplus
    # 
    # Each transfer moves one duck from a column with a surplus to a column with a deficit.
    # 
    # > minimum_transfers = total_imbalance // 2
    # > minimum_transfers = sum(abs(ducks - target) for duck in input) // 2
    def BalanceFlock(self, input):  
        target = sum(input) // len(input)
        return sum(abs(duck - target) for duck in input) // 2

    def pt1(self, input):
        self.debug(input)

        return self.MoveDucks(input)

    def pt2(self, input):
        self.debug(input)

        return self.SimulateBalancingFlock(input)

    def pt3(self, input):
        self.debug(input)

        return self.BalanceFlock(input)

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

    solution = Solution(3, to_int=True)
    solution.part_3()
