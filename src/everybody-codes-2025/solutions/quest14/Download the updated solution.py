# puzzle prompt: https://everybody.codes/event/2025/quests/14

import time
from collections import deque

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 14

    _is_debugging = False

    def Parse(self, input):
        tiles = {
            x + y*1j: c == "#"
            for y, row in enumerate(input)
            for x, c in enumerate(row)
        }        

        return tiles

    def CheckFloor(self, tiles):
        queue = deque([0j])
        visited = set()
        next_tiles = {}

        diagonals = (1+1j, 1-1j, -1+1j, -1-1j)
        moves = (1, -1, 1j, -1j)

        while queue:
            position = queue.popleft()

            if position in visited or position not in tiles:
                continue

            visited.add(position)

            active = sum(tiles.get(position + diagonal, False) for diagonal in diagonals)

            if tiles[position]:
                next_tiles[position] = active % 2 == 1
            else:
                next_tiles[position] = active % 2 == 0

            for move in moves:
                if position + move in tiles and position + move not in visited:
                    queue.append(position + move)

        return next_tiles

    def FindMagicalTiles(self, input, rounds):
        tiles = self.Parse(input)

        total = 0

        for _ in range(rounds): 
            tiles = self.CheckFloor(tiles)

            total += sum(tiles.values())

        return total

    def pt1(self, input):
        self.debug(input)

        return self.FindMagicalTiles(input, 10)

    def pt2(self, input):
        self.debug(input)

        return self.FindMagicalTiles(input, 2025)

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
