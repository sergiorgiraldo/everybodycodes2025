# puzzle prompt: https://everybody.codes/event/2025/quests/1

import time

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 1

    _is_debugging = False

    def Parse(self, input):
        def move(instruction):
            direction = instruction[0]
            amount = int(instruction[1:])
            return -amount if direction == "L" else amount

        names = input[0].split(",")
        instructions = input[2].split(",")

        return names, list(map(move, instructions))

    def FindMyName(self, input):
        names, moves = self.Parse(input)

        index = 0

        for move in moves:
            index = max(0, min(index + move, len(names) - 1))

        return names[index]

    def FindMyFirstParent(self, input):
        names, moves = self.Parse(input)

        index = sum(moves) % len(names)

        return names[index]

    def FindMySecondParent(self, input):
        names, moves = self.Parse(input)

        for move in moves:
            move %= len(names)
            names[0], names[move] = names[move], names[0]

        return names[0]

    def pt1(self, input):
        self.debug(input)

        return self.FindMyName(input)

    def pt2(self, input):
        self.debug(input)

        return self.FindMyFirstParent(input)

    def pt3(self, input):
        self.debug(input)

        return self.FindMySecondParent(input)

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
