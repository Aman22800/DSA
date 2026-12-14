
        
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        # Function to count pyramids in one direction
        def count(grid):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            # Traverse from bottom to top because
            # we need the DP values of the row below
            for i in range(m - 1, -1, -1):
                for j in range(n):

                    # A barren cell cannot be part of a pyramid
                    if grid[i][j] == 1:

                        # Boundary cells cannot expand into a wider pyramid
                        # So their maximum possible height is 1
                        if i == m - 1 or j == 0 or j == n - 1:
                            dp[i][j] = 1

                        else:
                            # To extend the pyramid by one row,
                            # the three supporting positions below
                            # must support pyramids themselves.
                            #
                            # Take the minimum because the smallest
                            # supporting height limits the expansion.
                            dp[i][j] = 1 + min(
                                dp[i + 1][j - 1],  # Bottom-left
                                dp[i + 1][j],      # Bottom-middle
                                dp[i + 1][j + 1]   # Bottom-right
                            )

                        # Height 1 represents just a single cell,
                        # which is NOT considered a valid pyramid.
                        # Therefore, count all additional possible heights.
                        ans += dp[i][j] - 1

            return ans

        # Count normal pyramids
        ans = count(grid)

        # Reverse the rows so that normal pyramid logic
        # can now count inverse pyramids in the original grid
        grid.reverse()

        ans += count(grid)

        return ans
