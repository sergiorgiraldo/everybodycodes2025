# puzzle prompt: https://everybody.codes/event/2025/quests/2

import time
from ast import literal_eval

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2025
    _quest = 2

    _is_debugging = False

    def add(self, complex1, complex2):
        X1,Y1 = complex1
        X2,Y2 = complex2

        return [X1 + X2, Y1 + Y2]
    
    def multiply(self, complex1, complex2):
        X1,Y1 = complex1
        X2,Y2 = complex2
        
        return [X1 * X2 - Y1 * Y2, X1 * Y2 + Y1 * X2]
    
    def divide(self, complex1, complex2):
        X1,Y1 = complex1
        X2,Y2 = complex2
        
        return [int(X1 / X2), int(Y1 / Y2)]

    def GetFinalNumber(self, input):
        start_nb = literal_eval(input.split("=")[1])
        
        final_nb = [0,0]
        
        for _ in range(3):
            final_nb = self.multiply(final_nb,final_nb)
            final_nb = self.divide(final_nb,[10,10])
            final_nb = self.add(final_nb,start_nb)
        
        return str(final_nb).replace(" ", "")

    def pt1(self, input):
        self.debug(input)

        return self.GetFinalNumber(input)

    def pt2(self, input):
        self.debug(input)

        res = 0

        return res

    def pt3(self, input):
        self.debug(input)

        res = 0

        return res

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

    #solution = Solution(2)
    #solution.part_2()

    #solution = Solution(3)
    #solution.part_3()
