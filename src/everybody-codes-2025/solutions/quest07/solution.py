# puzzle prompt: https://everybody.codes/event/2025/quests/7

import time

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 7

    _is_debugging = False

    def Parse(self, input):
        names, instructions = input[0], input[2:]

        names = names.split(",")
        rules = {}

        for instruction in instructions:
            left, right = instruction.split(" > ")
            rules[left] = set(right.split(","))

        return names, rules

    def IsValid(self, name, rules):
        for left, right in zip(name[:-1], name[1:]):
            if right not in rules.get(left, set()):
                return False
            
        return True
    
    def GetName(self, input):
        names, rules = self.Parse(input)

        wrong = set()

        for name in names:
            if not self.IsValid(name, rules):
                wrong.add(name)

        return ",".join(set(names) - wrong)

    def GetAllNames(self, input):
        names, rules = self.Parse(input)

        res = sum(
            i for i, name in enumerate(names, start=1)
            if self.IsValid(name, rules)
        )

        return res

    def Generate(self, rules, current, total):
        if 7 <= len(current) <= 11: #magic numbers from the puzzle
            total.add(current)

        if len(current) >= 11:
            return

        for char in rules.get(current[-1], set()):
            self.Generate(rules, current + char, total)


    def GetUniqueNames(self, input):
        prefixes, rules = self.Parse(input)
        
        total = set()

        for prefix in prefixes:
            if self.IsValid(prefix, rules):
                self.Generate(rules, prefix, total)

        return len(total)

    def pt1(self, input):
        self.debug(input)

        return self.GetName(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetAllNames(input)

    def pt3(self, input):
        self.debug(input)

        return self.GetUniqueNames(input)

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
