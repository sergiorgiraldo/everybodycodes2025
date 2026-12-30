# puzzle prompt: https://everybody.codes/event/2025/quests/13

import time

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 13

    _is_debugging = False

    def Parse(self, input):
        return [tuple(map(int,line.split("-"))) for line in input]

    def FindDialValue(self, ranges, index, reverse):
        if reverse:
            ranges = ranges[::-1]

        for a, b in ranges:
            size = b - a + 1

            if index < size:
                return b - index if reverse else a + index

            index -= size

    def GetRangeSize(self, rng):
        a,b = rng

        return b - a + 1

    def TurnFirstDial(self, input):
        dial = [1] + input[::2] + input[1::2][::-1]
        
        return dial[2025 % len(dial)] #magic number from the puzzle

    def TurnOtherDial(self, input, turns):
        ranges = self.Parse(input)

        wheel_size = 1 + sum(map(self.GetRangeSize, ranges))
        target_position = turns % wheel_size

        if target_position == 0:
                return 1

        forward_size = sum(map(self.GetRangeSize, ranges[::2]))

        if target_position <= forward_size:
            return self.FindDialValue(
                ranges[::2], 
                target_position - 1,
                reverse=False)
        else:
            return self.FindDialValue(
                ranges[1::2],
                target_position - forward_size - 1,
                reverse=True
            )

    def pt1(self, input):
        self.debug(input)

        return self.TurnFirstDial(input)

    def pt2(self, input):
        self.debug(input)

        return self.TurnOtherDial(input, 20252025) #magic number from the puzzle

    def pt3(self, input):
        self.debug(input)

        return self.TurnOtherDial(input, 202520252025) #magic number from the puzzle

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

    solution = Solution(2)
    solution.part_2()

    solution = Solution(3)
    solution.part_3()
