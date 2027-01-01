# puzzle prompt: https://everybody.codes/event/2025/quests/19

import time
from heapq import heappush, heappop
from collections import defaultdict

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 19

    _is_debugging = False

    def Parse(self, input):
        walls = defaultdict(set)

        for line in input:
            x, y, height = map(int, line.split(","))
            walls[x].update(range(y, y + height)) # these are the passages

        return walls

    # suppose the flapbird at height y1 and need to reach height y2 after d horizontal steps
    # delta = y2 - y1
    # every flap is 1/-1 hence flaps = (d + delta) // 2
    # notice the movements are: 1 + 1j, 1 - 1j, going horz also go vert
    # notice the flaps must be integers, not floats
    # thus the constraints:
    #   abs(delta) <= d 
    #   (d + delta) % 2 == 0 

    def FindPassage(self, input):
        walls = self.Parse(input)

        states = {0: 0}
        previous_x = 0

        for x, heights in sorted(walls.items()):
            distance = x - previous_x
            next_states = {}

            for y in heights:
                best = float("inf")

                for previous_y, cost in states.items():
                    delta = y - previous_y

                    if abs(delta) > distance:
                        continue

                    if (distance + delta) % 2:
                        continue

                    flaps = (distance + delta) // 2
                    best = min(best, cost + flaps)

                if best != float("inf"):
                    next_states[y] = best

            states = next_states
            previous_x = x

            if not states:
                return None

        return min(states.values())

    #for parts 1 and 2 I used Dijkstra but part 3 has walls on the millions range
    # def FindPassage(self, input):
    #     walls = self.Parse(input)

    #     target = max(walls)

    #     queue = [(0, 0, 0j)]
    #     visited = set()
    #     counter = 0

    #     while queue:
    #         cost, _, position = heappop(queue)

    #         if position in visited:
    #             continue

    #         visited.add(position)

    #         if position.real == target:
    #             return cost

    #         for move, flap in [(1 + 1j, 1), (1 - 1j, 0)]:
    #             candidate = position + move

    #             x = int(candidate.real)
    #             y = int(candidate.imag)

    #             if y < 0:
    #                 continue

    #             if x in walls and y not in walls[x]:
    #                 continue

    #             if candidate not in visited:
    #                 counter += 1
    #                 heappush(queue, (cost + flap, counter, candidate))        

    def pt1(self, input):
        self.debug(input)

        return self.FindPassage(input)

    def pt2(self, input):
        self.debug(input)

        return self.FindPassage(input)

    def pt3(self, input):
        self.debug(input)

        return self.FindPassage(input)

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
