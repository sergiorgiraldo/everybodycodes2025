# puzzle prompt: https://everybody.codes/event/2025/quests/12

import time

from collections import deque
import itertools

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 12

    _is_debugging = False

    def Parse(self, input):
        return [[int(c) for c in line] for line in input]

    def IgniteBarrels(self, grid, start_x, start_y, visited):
        width, height = len(grid[0]), len(grid)

        moves = [(-1, 0), (0, -1), (1, 0), (0, 1)]

        queue = deque([(start_x, start_y)])
        visited.add((start_x, start_y))

        while queue:
            x, y = queue.popleft()

            for dx, dy in moves:
                candidate_x, candidate_y = x + dx, y + dy

                if not (0 <= candidate_x < width and 0 <= candidate_y < height):
                    continue

                if (candidate_x, candidate_y) in visited:
                    continue

                #explode if adjacent barrel is less or equal
                if grid[candidate_y][candidate_x] <= grid[y][x]:
                    visited.add((candidate_x, candidate_y))
                    queue.append((candidate_x, candidate_y))

        return visited  

    def ChainReact(self, grid):
        visited = set()
        
        for x, y in [(0, 0), (len(grid[0]) - 1, len(grid) - 1)]:
            visited = self.IgniteBarrels(grid, x, y, visited)
        
        return len(visited)        

    # I assume that there is only one best way to explode each time
    def OptimizeChainReaction(self, grid):
        width, height = len(grid[0]), len(grid)

        def get_number(pos):
            return grid[pos[1]][pos[0]]

        sorted_coords = sorted(
            itertools.product(range(width), range(height)),
            key=get_number,
            reverse=True,
        )

        visited = set()

        for _ in range(3):
            curr_best_exploded = visited

            # for the greedy algorithm, each candidate must be evaluated against 
            # the same set of previously destroyed barrels, hence the .copy()
            for x, y in sorted_coords:
                exploded = self.IgniteBarrels(grid, x, y, visited.copy())

                if len(exploded) > len(curr_best_exploded):
                    curr_best_exploded = exploded

            visited = curr_best_exploded

            sorted_coords = [
                position for position in sorted_coords
                if position not in visited
            ]

        return len(visited)     

    def pt1(self, input):
        self.debug(input)
        
        grid = self.Parse(input)

        return len(self.IgniteBarrels(grid, 0, 0, set()))

    def pt2(self, input):
        self.debug(input)

        grid = self.Parse(input)

        return self.ChainReact(grid)
    
    def pt3(self, input):
        self.debug(input)

        grid = self.Parse(input)

        return self.OptimizeChainReaction(grid)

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
