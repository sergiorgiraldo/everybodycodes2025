# puzzle prompt: https://everybody.codes/event/2025/quests/2

import time
from ast import literal_eval

from ..base.everybodycodes import *


class Solution(InputAsStringSolution):
    _year = 2025
    _quest = 2

    _is_debugging = False

    def Add(self, complex1, complex2):
        X1, Y1 = complex1
        X2, Y2 = complex2

        return [X1 + X2, Y1 + Y2]

    def Multiply(self, complex1, complex2):
        X1, Y1 = complex1
        X2, Y2 = complex2

        return [X1 * X2 - Y1 * Y2, X1 * Y2 + Y1 * X2]

    def Divide(self, complex1, complex2):
        X1, Y1 = complex1
        X2, Y2 = complex2

        return [int(X1 / X2), int(Y1 / Y2)]

    def GetFinalNumber(self, input):
        start_nb = literal_eval(input.split("=")[1])

        final_nb = [0, 0]

        for _ in range(3):  # magic number from the puzzle
            final_nb = self.Multiply(final_nb, final_nb)
            final_nb = self.Divide(final_nb, [10, 10])  # magic number from the puzzle
            final_nb = self.Add(final_nb, start_nb)

        return str(final_nb).replace(" ", "")

    def CheckPoint(self, point):
        final_nb = [0, 0]

        for _ in range(100):  # magic number from the puzzle
            final_nb = self.Multiply(final_nb, final_nb)
            final_nb = self.Divide(
                final_nb, [100000, 100000]
            )  # magic number from the puzzle
            final_nb = self.Add(final_nb, point)

            if (
                -1000000 <= final_nb[0] <= 1000000 >= final_nb[1] >= -1000000
            ):  # magic number from the puzzle
                continue

            return False

        return True

    # i made a text file and asked chatgpt to generate an image from it
    def EngraveSymbol(self, input, big_grid):
        top_left = literal_eval(input.split("=")[1])
        left, top = top_left

        bottom_right = self.Add(top_left, [1000, 1000])
        right, bottom = bottom_right

        count = 0

        step = 1 if big_grid else 10
        #        filename = "symbol.input.pt3.txt" if big_grid else "symbol.input.pt2.txt"

        for y in range(top, bottom + 1, step):
            for x in range(left, right + 1, step):
                if self.CheckPoint([x, y]):
                    count += 1

        #        with open(filename,"w") as f:
        #            print(file=f)
        #            for y in range(top, bottom + 1, step):
        #                for x in range(left, right + 1, step):
        #                    if self.CheckPoint([x,y]):
        #                        count += 1
        #                        print(end="X",file=f)
        #                    else:
        #                        print(end=".",file=f)
        #                print(file=f)
        #            print(file=f, flush = True)

        return count

    def pt1(self, input):
        self.debug(input)

        return self.GetFinalNumber(input)

    def pt2(self, input):
        self.debug(input)

        return self.EngraveSymbol(input, False)

    def pt3(self, input):
        self.debug(input)

        return self.EngraveSymbol(input, True)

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
