# puzzle prompt: https://everybody.codes/event/2025/quests/9

import time
from math import prod
from itertools import combinations, permutations

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 9

    _is_debugging = False

    def Parse(self, input):
        return [
            (int(id), dna)
            for id, dna in (line.split(":") for line in input)
        ]

    # see if a dragonduck can be a child of the parents
    def GetSimilarity(self, child, parents):
        matches = [0] * len(parents)

        for base_1, *parent_bases in zip(child, *parents):
            if base_1 not in parent_bases:
                return 0

            for parent, base_2 in enumerate(parent_bases):
                matches[parent] += base_1 == base_2

        return prod(matches)

    def FindChild(self, input):
        scales = self.Parse(input)
        sequences = [dna for _, dna in scales]

        for i, child in enumerate(sequences):
            parents = [
                dna for j, dna in enumerate(sequences)
                if i != j
            ]

            similarity = self.GetSimilarity(child, parents)

            if similarity:
                return similarity

    def FindChildren(self, input):
        scales = self.Parse(input)
        sequences = [dna for _, dna in scales]

        similarity = 0

        for child, *parents in permutations(sequences, 3):
            if parents[0] > parents[1]:
                continue

            similarity += self.GetSimilarity(child, parents)

        return similarity

    #like day 8 it is slow but not an absurd, 40 secs. lets see until which day it is possible not to optimize :)
    def FindLargestFamily(self, input):
        scales = self.Parse(input)
        sequences = [dna for _, dna in scales]

        # Initially, each dragonduck belongs to its own family
        family = {id: id for id, _ in scales}

        def get_family(id):
            if family[id] != id:
                family[id] = get_family(family[id])
            return family[id]

        def union(a, b):
            family[get_family(a)] = get_family(b)

        # Find all valid parent-child relationships
        for child_idx, child in enumerate(sequences):
            for parent1_idx, parent2_idx in combinations(
                (i for i in range(len(sequences)) if i != child_idx), 2
            ):
                parents = [sequences[parent1_idx], sequences[parent2_idx]]

                if self.GetSimilarity(child, parents):
                    child_id = scales[child_idx][0]
                    parent1_id = scales[parent1_idx][0]
                    parent2_id = scales[parent2_idx][0]

                    union(child_id, parent1_id)
                    union(child_id, parent2_id)

        # Group dragonducks by family
        families = {}
        for id, _ in scales:
            root = get_family(id)
            families.setdefault(root, []).append(id)

        largest = max(families.values(), key=len)

        return sum(largest)

    def pt1(self, input):
        self.debug(input)

        return self.FindChild(input)

    def pt2(self, input):
        self.debug(input)

        return self.FindChildren(input)

    def pt3(self, input):
        self.debug(input)

        return self.FindLargestFamily(input)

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
