# puzzle prompt: https://everybody.codes/event/2025/quests/18

import re
import time
from itertools import batched

import z3

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 18

    _is_debugging = False

    def Parse(self, input, part=1):
        regex_header = re.compile(r"^Plant (\d+) with thickness (-?\d+):$")
        regex_free_row = re.compile(r"- free branch with thickness (-?\d+)")
        regex_row = re.compile(r"^- branch to Plant (\d+) with thickness (-?\d+)$")
        regex_bits = re.compile(r"^[01]\s")

        plants = {}

        for line in input:
            if groups := regex_header.match(line):
                plant, thickness = map(int, groups.groups())
                latest_plant = plants[plant] = (thickness, [])
            elif groups := regex_free_row.match(line):
                (thickness,) = map(int, groups.groups())
                latest_plant[1].append((None, thickness))
            elif groups := regex_row.match(line):
                plant, thickness = map(int, groups.groups())
                latest_plant[1].append((plant, thickness))

        if part == 2:
            bits = [
                list(map(int, line.split())) for line in input if regex_bits.match(line)
            ]

        if part == 1:
            return plants
        else:
            return plants, bits

    def GetBrightness(self, tree, branch):
        if branch is None:
            return 1

        thickness, branches = tree[branch]

        if branches[0][0] is None:
            return thickness

        incoming = sum(
            self.GetBrightness(tree, plant) * thickness for plant, thickness in branches
        )

        if incoming >= thickness:
            return incoming

        return 0

    def GetTotalBrightness(self, input):
        tree, bits = self.Parse(input, 2)

        last_plant = max(tree)

        last_thickness = tree[last_plant][0]

        free_branches = [
            branch
            for branch, (_, ((first_branch, _), *_)) in tree.items()
            if first_branch is None
        ]

        total = 0

        for bits in bits:
            for branch, bit in zip(free_branches, bits):
                tree[branch] = (bit, [(None, bit)])

            brightness = self.GetBrightness(tree, last_plant)

            if brightness >= last_thickness:
                total += brightness

        return total

    # Each free branch i is represented by a Boolean variable:
    #     b[i] in {0, 1}
    # Energy is:
    #     E[i] = b[i]
    # For each non-free plant i, the incoming energy is the weighted sum of the energy emitted by its connected plants:
    #     I[i] = sum(w[i,j] * E[j] for j connected to i)
    # where:
    #     I[i]   = total incoming energy of plant i
    #     E[j]   = energy emitted by connected plant j
    #     w[i,j] = thickness of the connecting branch
    #     T[i]   = thickness of plant i
    #
    # A plant emits energy only when its incoming energy is greater than or equal to its thickness:
    #     E[i] = I[i]  if I[i] >= T[i]
    #     E[i] = 0     otherwise
    # I want to maximize its emitted energy:
    #     maximize E[f]
    #
    # Subject to:
    #     b[i] in {0, 1}
    #     I[i] = sum(w[i,j] * E[j])
    #     E[i] = I[i] if I[i] >= T[i], otherwise 0
    def GetMaxBrightness(self, input):
        tree, bits = self.Parse(input, 2)

        last_plant = max(tree)

        last_thickness = tree[last_plant][0]

        free_branches = [
            branch
            for branch, (_, ((first_branch, _), *_)) in tree.items()
            if first_branch is None
        ]

        def get_brightness_z3(branch):
            if branch is None:
                return 1
            thickness, branches = tree[branch]
            if branches[0][0] is None:
                return thickness
            incoming = sum(
                get_brightness_z3(plant) * thickness for plant, thickness in branches
            )
            return z3.If(incoming < thickness, 0, incoming)

        bits_z3 = [z3.Bool(f"b{i}") for i in free_branches]
        for branch, bit in zip(free_branches, bits_z3):
            tree[branch] = (bit, [(None, bit)])
        e = get_brightness_z3(last_plant)
        expr = z3.If(e < last_thickness, 0, e)

        optimal = z3.Optimize()
        out_energy = z3.Int("out_energy")
        optimal.add(out_energy == expr)
        h = optimal.maximize(out_energy)
        optimal.check()
        best = optimal.upper(h).py_value()

        total = 0
        for bit_list in bits:
            solver = z3.Solver()
            solver.add(
                out_energy == expr,
                *(bit == bool(val) for bit, val in zip(bits_z3, bit_list)),
            )
            solver.check()
            m = solver.model()
            res = m[out_energy].py_value()
            if res:
                total += best - res

        # print()
        # self.plot_all_bit_lists(bit_lists)
        # print()
        # best_model = optimal.model()
        # self.plot_bit_list([best_model[b].py_value() for b in bits])
        # print()

        return total

    def plot_bit_list(self, bit_list):
        BLOCK_CHARS = " █"
        for row in batched(bit_list, 9):
            print(*(BLOCK_CHARS[bit] * 2 for bit in row), sep="")

    def plot_all_bit_lists(self, bit_lists, num_cols=10):
        BLOCK_CHARS = " █"
        row_sep = "+" + ("-" * 9 * 2 + "+") * num_cols
        print(row_sep)
        for bls in batched(bit_lists, num_cols):
            for groups in zip(*(batched(bl, 9) for bl in bls)):
                print(end="|")
                for row in groups:
                    print(*(BLOCK_CHARS[bit] * 2 for bit in row), sep="", end="|")
                print()
            print(row_sep)

    def pt1(self, input):
        self.debug(input)

        tree = self.Parse(input)

        return self.GetBrightness(tree, max(tree))

    def pt2(self, input):
        self.debug(input)

        return self.GetTotalBrightness(input)

    def pt3(self, input):
        self.debug(input)

        return self.GetMaxBrightness(input)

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
