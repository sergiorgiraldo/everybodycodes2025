# puzzle prompt: https://everybody.codes/event/2025/quests/20

import time
from collections import deque

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 20

    _is_debugging = False

    def Parse(self, input, part):
        if part == 1:
            return {
                x + y*1j
                for y, row in enumerate(input)
                for x, cell in enumerate(row)
                if cell == "T"
            }
        else: 
            trampolines = set()
            start = None
            end = None

            for y, row in enumerate(input):
                for x, cell in enumerate(row):
                    pos = x + y * 1j

                    if cell in "TSE":
                        trampolines.add(pos)

                    if cell == "S":
                        start = pos

                    elif cell == "E":
                        end = pos

            return trampolines, start, end   
    
    def Jump(self, input):
        trampolines = self.Parse(input, 1)

        pairs = 0

        for trampoline in trampolines:
            x = int(trampoline.real)
            y = int(trampoline.imag)

            # Check the trampoline to the right
            if trampoline + 1 in trampolines:
                pairs += 1

            # Check the trampoline below
            if (x + y) % 2 == 1:
                if trampoline + 1j in trampolines:
                    pairs += 1

        return pairs

    #bfs
    def ReachGoldenTrampoline(self, input):
        trampolines, start, end = self.Parse(input, 2)

        queue = deque([(start, 0)])
        visited = {start}

        while queue:
            position, jumps = queue.popleft()

            if position == end:
                return jumps

            x = int(position.real)
            y = int(position.imag)

            # Horizontal neighbors
            candidates = [position - 1, position + 1]

            # Vertical neighbor depends on triangle orientation
            if (x + y) % 2 == 0:
                candidates.append(position - 1j)
            else:
                candidates.append(position + 1j)

            for candidate in candidates:
                if candidate in trampolines and candidate not in visited:
                    visited.add(candidate)
                    queue.append((candidate, jumps + 1))

        return -1    

    # part 3 is still a bfs problem and i can precompute the rotations before doing it

    def Rotate(self, pos, size):
        x = int(pos.real)
        y = int(pos.imag)

        offset = x - y
        column = offset // 2

        if offset % 2 == 0:
            other = size - 1 - y - column
            new_x = column + 2 * other
        else:
            other = size - 2 - y - column
            new_x = column + 2 * other + 1

        new_y = column

        return new_x + new_y * 1j    

    def Rotations(self, trampolines, size):
        maps = [trampolines]

        for _ in range(2):
            rotated = set()

            for position in maps[-1]:
                rotated.add(self.Rotate(position, size))

            maps.append(rotated)

        return maps

    def ReachEnergySphere(self, input):
        trampolines, start, end = self.Parse(input, 3)

        size = len(input)
        maps = self.Rotations(trampolines, size)

        ends = [end]

        for _ in range(2):
            ends.append(self.Rotate(ends[-1], size))

        queue = deque([(start, 0, 0)])
        visited = {(start, 0)}

        while queue:
            position, rotation, jumps = queue.popleft()

            if position == ends[rotation]:
                return jumps

            next_rotation = (rotation + 1) % 3
            next_map = maps[next_rotation]

            x = int(position.real)
            y = int(position.imag)

            candidates = [position, position - 1, position + 1]

            if (x + y) % 2 == 0:
                candidates.append(position - 1j)
            else:
                candidates.append(position + 1j)

            for candidate in candidates:
                state = (candidate, next_rotation)

                if candidate not in next_map:
                    continue

                if state in visited:
                    continue

                visited.add(state)
                queue.append((candidate, next_rotation, jumps + 1))

        return -1
    
    def pt1(self, input):
        self.debug(input)

        return self.Jump(input)

    def pt2(self, input):
        self.debug(input)

        return self.ReachGoldenTrampoline(input)

    def pt3(self, input):
        self.debug(input)

        return self.ReachEnergySphere(input)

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
