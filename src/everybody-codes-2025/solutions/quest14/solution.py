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
            x + y * 1j: (char == "#")
            for y, row in enumerate(input)
            for x, char in enumerate(row)
        }

        return tiles

    def CheckFloor(self, tiles):
        queue = deque([0j])
        visited = set()
        next_tiles = {}

        diagonals = (1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j)
        moves = (1, -1, 1j, -1j)

        while queue:
            position = queue.popleft()

            if position in visited or position not in tiles:
                continue

            visited.add(position)

            active = sum(
                tiles.get(position + diagonal, False) for diagonal in diagonals
            )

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

    # asssume it will repeat a pattern and pattern is single
    def DestroyOrb(self, input):
        target = self.Parse(input)

        size = 34  # magic number from the puzzle

        # from the puzzle, start with a full inactive 34 x 34 grid
        tiles = {x + y * 1j: False for y in range(size) for x in range(size)}

        # from the puzzle, only compare the center
        offset = (size - len(input)) // 2
        center = {
            position + offset + offset * 1j: active
            for position, active in target.items()
        }

        def matches():
            return all(tiles[position] == active for position, active in center.items())

        def state():
            return bytes(tiles[x + y * 1j] for y in range(size) for x in range(size))

        seen = {state(): 0}
        hits = []
        rounds = 1_000_000_000  # magic number from the puzzle

        for round_nb in range(1, rounds + 1):
            tiles = self.CheckFloor(tiles)

            if matches():
                hits.append((round_nb, sum(tiles.values())))

            key = state()

            # grid eventually repeats a previous state
            if key in seen:
                start = seen[key]
                period = round_nb - start
                # print(f'period {period}') <- 4095, both in test and input
                break

            seen[key] = round_nb
        else:
            return sum(active for _, active in hits)

        # calculate how many complete cycles fit into the remaining rounds, and add the contribution from the final partial cycle.
        cycle_hits = [
            (round_nb - start, active)
            for round_nb, active in hits
            if start < round_nb <= start + period
        ]
        cycles, remainder = divmod(rounds - start, period)

        total = sum(active for round_nb, active in hits if round_nb <= start)
        total += cycles * sum(active for _, active in cycle_hits)
        total += sum(active for round_nb, active in cycle_hits if round_nb <= remainder)

        return total

    def pt1(self, input):
        self.debug(input)

        return self.FindMagicalTiles(input, 10)

    def pt2(self, input):
        self.debug(input)

        return self.FindMagicalTiles(input, 2025)

    def pt3(self, input):
        self.debug(input)

        return self.DestroyOrb(input)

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
