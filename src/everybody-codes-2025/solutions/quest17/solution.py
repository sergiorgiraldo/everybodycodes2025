# puzzle prompt: https://everybody.codes/event/2025/quests/17

import time
from heapq import heappush, heappop

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 17

    _is_debugging = False

    def Parse(self, input, part=1):
        grid = {}
        volcano = None
        start = None

        for y, line in enumerate(input):
            for x, char in enumerate(line):
                position = complex(x, y)

                if char == "@":
                    volcano = position
                elif char == "S":
                    start = position
                    grid[position] = 0
                else:
                    grid[position] = int(char)

        if part == 3:
            return grid, volcano, start
        else:
            return grid, volcano

    def CalculateLavaBlast(self, input, radius):        
        grid, volcano = self.Parse(input)

        blast = sum(
            value
            for pos, value in grid.items()
            if (pos.real - volcano.real)**2
            + (pos.imag - volcano.imag)**2 <= radius**2
        )

        return blast

    def IdentifyWorstScenario(self, input):
        grid, volcano = self.Parse(input)

        max_x = max(pos.real for pos in grid)
        max_y = max(pos.imag for pos in grid)

        max_radius = int(min(
            volcano.real,
            volcano.imag,
            max_x - volcano.real,
            max_y - volcano.imag
        ))

        worst = float("-inf")
        worst_radius = 0
        previous_blast = 0

        for radius in range(1, max_radius + 1):
            blast = self.CalculateLavaBlast(input, radius)

            destruction = blast - previous_blast
            previous_blast = blast

            if destruction > worst:
                worst = destruction
                worst_radius = radius

        return worst_radius * worst

    # Dijkstra, with an additional state, crossed (0 or 1)
    # imagine a horizontal ray extending east from the volcano. Every time your path crosses that ray, toggle crossed
    # ---> the imaginary ray
    # #### the path loop
    """
    . . . . . . . . . . .
    . . . # # # # # # . .
    . . . # . . . . # . .
    . . . # . . . . # . .
    . . . # . . . . # . .
    . . . # . @ - - X - >
    . . . # . . . . # . .
    . . . # . . . . # . .
    . . . # # # # # # . .
    """
    # a closed path returning to S with crossed == 1 has an odd winding number around the volcano
    # then I can detect a loop enclosing the volcano without storing the entire path.    
    def CreateRecurliaLoop(self, grid, volcano, start, radius):
        allowed = {
            position for position in grid
            if abs(position - volcano) ** 2 > radius ** 2
        }

        if start not in allowed:
            return None

        distances = {(start, 0): 0}
        queue = [(0, 0, start, 0)]
        counter = 0

        directions = (1, -1, 1j, -1j)

        while queue:
            time, _, position, crossed = heappop(queue)

            if time != distances[(position, crossed)]:
                continue

            if position == start and crossed == 1:
                return time

            for direction in directions:
                candidate = position + direction

                if candidate not in allowed:
                    continue

                # Cross the horizontal ray east of the volcano
                crossing = (
                    position.real == candidate.real
                    and position.real > volcano.real
                    and min(position.imag, candidate.imag) == volcano.imag
                )

                new_crossed = crossed ^ int(crossing)
                new_time = time + grid[candidate]

                state = (candidate, new_crossed)

                if new_time < distances.get(state, float("inf")):
                    distances[state] = new_time
                    counter += 1

                    heappush(
                        queue,
                        (new_time, counter, candidate, new_crossed)
                    )

        return None

    def FindBestLoop(self, input):
        grid, volcano, start = self.Parse(input, 3)

        grid[start] = 0

        max_radius = int(abs(start - volcano))

        best_time = float("inf")

        for radius in range(max_radius):
            time = self.CreateRecurliaLoop(grid, volcano, start, radius)

            if time is None:
                continue

            if time // 30 <= radius:
                best_time = min(best_time, time)

        if best_time == float("inf"):
            return None

        return best_time * (best_time // 30)

    def pt1(self, input):
        self.debug(input)

        return self.CalculateLavaBlast(input, 10)

    def pt2(self, input):
        self.debug(input)

        return self.IdentifyWorstScenario(input)

    def pt3(self, input):
        self.debug(input)

        return self.FindBestLoop(input)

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
