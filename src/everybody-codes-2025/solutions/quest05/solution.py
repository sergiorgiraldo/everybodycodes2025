# puzzle prompt: https://everybody.codes/event/2025/quests/5

import time

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 5

    _is_debugging = False

    def Parse(self, input):
        return [
            (int(id), list(map(int, numbers.split(","))))
            for id, numbers in (line.split(":") for line in input)
        ]

    def GetQuality(self, numbers, include_levels=False):
        fishbone = []
        quality = 0

        for number in numbers:
            for segment in fishbone:
                if number < segment[1] and segment[0] is None:
                    segment[0] = number
                    break
                elif number > segment[1] and segment[2] is None:
                    segment[2] = number
                    break
            else:
                fishbone.append([None, number, None])
                quality = int("".join(str(segment[1]) for segment in fishbone))

        if not include_levels:
            return quality
        
        levels = [
            int("".join(str(number) for number in segment if number is not None))
            for segment in fishbone
        ]

        return quality, levels

    def EvaluateSword(self, input):
        hilts = self.Parse(input)

        return self.GetQuality(hilts[0][1])

    def EvaluateSwords(self, input):
        hilts = self.Parse(input)

        qualities = [self.GetQuality(numbers) for _, numbers in hilts]

        return max(qualities) - min(qualities)

    def GetBestSword(self, input):
        hilts = self.Parse(input)

        qualities = [(self.GetQuality(numbers, True), id) for id, numbers in hilts]
        qualities.sort(reverse=True)

        return sum(idx * id for idx, (_, id) in enumerate(qualities, 1))
    
    def pt1(self, input):
        self.debug(input)

        return self.EvaluateSword(input)

    def pt2(self, input):
        self.debug(input)

        return self.EvaluateSwords(input)

    def pt3(self, input):
        self.debug(input)

        return self.GetBestSword(input)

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
