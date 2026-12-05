from collections import defaultdict


class CountSquares:

    def __init__(self):
        self.pts_count = defaultdict(int)
        self.pts = []

    def add(self, point: list[int]) -> None:
        x, y = point
        self.pts_count[(x, y)] += 1
        self.pts.append((x, y))

    def count(self, point: list[int]) -> int:
        px, py = point
        res = 0

        for x, y in self.pts:
            # Must form a non-degenerate square with equal horizontal & vertical sides
            if abs(px - x) != abs(py - y) or px == x or py == y:
                continue

            # Multiply counts of the other two corners: (px, y) and (x, py)
            res += self.pts_count[(px, y)] * self.pts_count[(x, py)]

        return res
