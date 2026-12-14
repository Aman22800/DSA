class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n=len(grid)
        pairs=0
        rows=defaultdict(int)

        for row in grid:
            rows[tuple(row)]+=1
        for col in range(n):
            cols=tuple(grid[r][col] for r in range(n))

            if cols in rows:
                pairs+=rows[cols]
        return pairs
        