# puzzle prompt: https://everybody.codes/event/2025/quests/6

import time
from collections import Counter

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2025
    _quest = 6

    _is_debugging = False

    def FindSwordMentors(self, input):
        mentors = []
        
        res = 0

        for i, skill in enumerate(input):
            if skill == "A":
                mentors.append(i)
            elif skill == "a":
                res += len(mentors)
        
        return res

    def FindAllMentors(self, input):
        mentors = {}

        res = 0
        
        for _, skill in enumerate(input):
            if skill.upper() == skill:
                mentors[skill] = mentors.get(skill, 0) + 1
            else:
                res += mentors.get(skill.upper(), 0)
        
        return res

    def PairNoviceMentors(self, input, reps, max_distance):
        tents = input * reps

        knights = Counter()

        pairs = 0

        for distance, skill in enumerate(tents):
            if skill.isupper() and distance <= max_distance:
                knights[skill] += 1

        for distance, skill in enumerate(tents):
            if skill.islower():
                pairs += knights[skill.upper()]

            left = distance - max_distance
            right = distance + max_distance + 1

            if left >= 0 and tents[left].isupper():
                knights[tents[left]] -= 1

            if right < len(tents) and tents[right].isupper():
                knights[tents[right]] += 1

        return pairs

    def pt1(self, input):
        self.debug(input)

        return self.FindSwordMentors(input)

    def pt2(self, input):
        self.debug(input)

        return self.FindAllMentors(input)

    def pt3(self, input, reps = 1000, distance = 1000):
        self.debug(input)

        return self.PairNoviceMentors(input, reps, distance)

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
