# puzzle prompt: https://everybody.codes/event/2025/quests/10

import time
from collections import deque
from functools import cache

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2025
    _quest = 10

    _is_debugging = False

    def Parse(self, input):
        board = {
            complex(x, y): char
            for y, row in enumerate(input)
            for x, char in enumerate(row)
        }

        dragon_start = next(position for position, char in board.items() if char == "D")
        sheeps = {position for position in board if board[position] == "S"}
        hides = {position for position in board if board[position] == "#"}
        
        return board, dragon_start, sheeps, hides

    def WalkTheDragon(self, input, rounds = 4):
        board, dragon_start, _, _ = self.Parse(input)

        moves = [
                1+2j, 1-2j, -1+2j, -1-2j,
                2+1j, 2-1j, -2+1j, -2-1j
                ]

        queue = deque([(dragon_start, 0)])
        visited = {dragon_start}

        while queue:
            position, steps = queue.popleft()

            if steps == rounds:
                continue

            for move in moves:
                candidate = position + move

                if candidate in board and candidate not in visited:
                    visited.add(candidate)
                    queue.append((candidate, steps + 1))

        # count visited sheeps
        sheeps = sum(board[position] == "S" for position in visited)

        return sheeps

    def WalkTheSheeps(self, input, rounds):
        board, dragon_start, sheeps, hides = self.Parse(input)

        moves = [
            1+2j, 1-2j, -1+2j, -1-2j,
            2+1j, 2-1j, -2+1j, -2-1j
        ]

        dragon = {dragon_start}
        total = 0

        for _ in range(rounds):

            # Dragon moves
            dragon = {
                position + move
                for position in dragon
                for move in moves
                if position + move in board
            }

            # Sheep eaten by dragon
            eaten = sheeps & dragon - hides
            total += len(eaten)
            sheeps -= eaten

            # Sheep move down
            sheeps = {
                position + 1j
                for position in sheeps
                if position + 1j in board
            }

            # Sheep moving onto dragon
            eaten = sheeps & dragon - hides
            total += len(eaten)
            sheeps -= eaten

        return total
    
    #as i thought in day 9, day 10 pt 3 needed memoization plus a dfs, solution was in the trillions
    def EatThemAll(self, input):
        board, dragon_start, sheeps, hides = self.Parse(input)

        sheeps = tuple(sorted(sheeps, key=lambda p: p.real))

        moves = [
            1+2j, 1-2j, -1+2j, -1-2j,
            2+1j, 2-1j, -2+1j, -2-1j
        ]

        @cache
        def walk(dragon, sheeps, sheeps_turn):
            if not sheeps: #ate all sheeps
                return 1

            total = 0

            if sheeps_turn:
                legal_move = False

                for i, position in enumerate(sheeps):
                    new_position = position + 1j

                    if new_position == dragon and new_position not in hides:
                        continue

                    legal_move = True

                    if new_position not in board: #escaped!
                        continue

                    new_sheeps = (
                        sheeps[:i] + (new_position,) + sheeps[i+1:]
                    )

                    total += walk(dragon, new_sheeps, False)

                if not legal_move:
                    total += walk(dragon, sheeps, False)

            else:
                for move in moves:
                    new_dragon = dragon + move

                    if new_dragon not in board:
                        continue

                    new_sheeps = tuple(
                        p for p in sheeps
                        if p != new_dragon or new_dragon in hides
                    )

                    total += walk(new_dragon, new_sheeps, True)

            return total

        return walk(dragon_start, sheeps, True)
    
    def pt1(self, input, rounds = 4):
        self.debug(input)

        return self.WalkTheDragon(input, rounds)

    def pt2(self, input, rounds = 20):
        self.debug(input)

        return self.WalkTheSheeps(input, rounds)

    def pt3(self, input):
        self.debug(input)

        return self.EatThemAll(input)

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
