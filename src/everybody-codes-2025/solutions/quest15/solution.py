# puzzle prompt: https://everybody.codes/event/2025/quests/15

import time
import heapq
import matplotlib.pyplot as plt

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2025
    _quest = 15

    _is_debugging = False

    def Parse(self, input):
        instructions = input.split(",")

        position = 0j
        direction = -1j

        walls = set()
        start = position

        for instruction in instructions:
            turn = instruction[0]
            distance = int(instruction[1:])

            if turn == "R":
                direction *= 1j
            else:
                direction *= -1j

            for _ in range(distance):
                position += direction
                walls.add(position)

        end = position

        return walls, start, end

    def Parse_Compressed(self, input):
        instructions = input.split(",")

        position = 0j
        direction = -1j

        segments = []
        xs = {0}
        ys = {0}

        for instruction in instructions:
            turn = instruction[0]
            distance = int(instruction[1:])

            direction *= 1j if turn == "R" else -1j

            next_position = position + direction * distance
            segments.append((position, next_position))

            for p in (position, next_position):
                x, y = int(p.real), int(p.imag)
                xs.update((x - 1, x, x + 1))
                ys.update((y - 1, y, y + 1))

            position = next_position

        return segments, 0j, position, sorted(xs), sorted(ys)

    def BuildMap_Compressed(self, segments, xs, ys):
        walls = set()

        for start, end in segments:
            x1, y1 = int(start.real), int(start.imag)
            x2, y2 = int(end.real), int(end.imag)

            if x1 == x2:
                for y in ys:
                    if min(y1, y2) <= y <= max(y1, y2):
                        walls.add(complex(x1, y))
            else:
                for x in xs:
                    if min(x1, x2) <= x <= max(x1, x2):
                        walls.add(complex(x, y1))

        return walls

    # Dijkstra
    def WalkTheMaze(self, walls, start, end):
        moves = (1, -1, 1j, -1j)

        queue = [(0, 0, start)]
        distances = {start: 0}
        previous = {}
        counter = 0

        while queue:
            distance, _, position = heapq.heappop(queue)

            if position == end:
                path = [end]

                while path[-1] != start:
                    path.append(previous[path[-1]])

                path.reverse()
                return distance, path

            if distance > distances[position]:
                continue

            for move in moves:
                next_position = position + move

                if next_position in walls and next_position != end:
                    continue

                next_distance = distance + 1

                if next_distance < distances.get(next_position, float("inf")):
                    distances[next_position] = next_distance
                    previous[next_position] = position

                    counter += 1
                    heapq.heappush(
                        queue,
                        (next_distance, counter, next_position)
                    )

        return None, []

    # still Dijkstra, but now a single movement might represent millions of steps
    def WalkTheMaze_Compressed(self, walls, xs, ys, start, end):
        queue = [(0, 0, start)]
        distances = {start: 0}
        previous = {}

        x_index = {x: i for i, x in enumerate(xs)}
        y_index = {y: i for i, y in enumerate(ys)}

        counter = 0

        while queue:
            distance, _, position = heapq.heappop(queue)

            if distance > distances[position]:
                continue

            if position == end:
                path = [end]

                while path[-1] != start:
                    path.append(previous[path[-1]])

                path.reverse()
                return distance, path

            x = int(position.real)
            y = int(position.imag)

            ix = x_index[x]
            iy = y_index[y]

            neighbors = []

            if ix > 0:
                neighbors.append(complex(xs[ix - 1], y))
            if ix < len(xs) - 1:
                neighbors.append(complex(xs[ix + 1], y))
            if iy > 0:
                neighbors.append(complex(x, ys[iy - 1]))
            if iy < len(ys) - 1:
                neighbors.append(complex(x, ys[iy + 1]))

            for next_position in neighbors:
                if next_position in walls and next_position != end:
                    continue

                cost = abs(next_position - position)
                next_distance = distance + cost

                if next_distance < distances.get(next_position, float("inf")):
                    distances[next_position] = next_distance
                    previous[next_position] = position

                    counter += 1
                    heapq.heappush(
                        queue,
                        (next_distance, counter, next_position)
                    )

        return None, []

    def PlotMap(self, walls, start, end, path, part):
        if path:
            filename = f"maze_part{part}.png"
        else:
            filename = f"maze_nopath_part{part}.png"
            
        _, ax = plt.subplots(figsize=(12, 12))

        # Walls
        ax.scatter(
            [p.real for p in walls],
            [p.imag for p in walls],
            c="black",
            marker="s",
            s=80 if part == 1 else 2,
            label="Walls"
        )

        # Shortest path
        if path:
            ax.plot(
                [p.real for p in path],
                [p.imag for p in path],
                c="blue",
                linewidth=2 if part == 1 else 0.8,
                label="Shortest path",
                zorder=3
            )

        # Start and end
        ax.scatter(
            start.real, start.imag,
            c="green",
            s=120 if part == 1 else 30,
            label="S",
            zorder=5
        )

        ax.scatter(
            end.real, end.imag,
            c="red",
            s=120 if part == 1 else 30,
            label="E",
            zorder=5
        )

        ax.invert_yaxis()
        ax.set_aspect("equal")

        if part != 1:
            ax.axis("off")
        else:
            ax.grid(True, alpha=0.3)

        ax.legend(loc="upper right")

        plt.tight_layout()
        plt.savefig(filename, dpi=300)
        plt.close()

    def PlotMap_Compressed(self, segments, start, end, path):
        _, ax = plt.subplots(figsize=(16, 16))

        # Draw wall segments
        for p1, p2 in segments:
            ax.plot(
                [p1.real, p2.real],
                [p1.imag, p2.imag],
                color="black",
                linewidth=0.5
            )

        # Draw shortest path
        if path:
            ax.plot(
                [p.real for p in path],
                [p.imag for p in path],
                color="red",
                linewidth=1.2,
                zorder=3
            )

        ax.scatter(start.real, start.imag, c="green", s=40, zorder=5)
        ax.scatter(end.real, end.imag, c="blue", s=40, zorder=5)

        ax.invert_yaxis()
        ax.set_aspect("equal")
        ax.axis("off")

        plt.tight_layout()
        if path:
            plt.savefig(f"maze_part3_input.png", dpi=300)
        else:    
            plt.savefig(f"maze_nopath_part3_input.png", dpi=300)
        plt.close()
        
    def pt1(self, input):
        walls, start, end = self.Parse(input)

        distance, path = self.WalkTheMaze(walls, start, end)

        self.PlotMap(walls, start, end, None, 1)
        self.PlotMap(walls, start, end, path, 1)

        return distance

    #same puzzle from pt1 but bigger
    def pt2(self, input):
        walls, start, end = self.Parse(input)

        distance, path = self.WalkTheMaze(walls, start, end)

        self.PlotMap(walls, start, end, None, 2)
        self.PlotMap(walls, start, end, path, 2)

        return distance

    #same puzzle from pt1 but even bigger
    def pt3(self, input):
        segments, start, end, xs, ys = self.Parse_Compressed(input)

        walls = self.BuildMap_Compressed(segments, xs, ys)

        distance, path = self.WalkTheMaze_Compressed(walls, xs, ys, start, end)

        self.PlotMap_Compressed(segments, start, end, None)
        self.PlotMap_Compressed(segments, start, end, path)

        return int(distance)
    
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
