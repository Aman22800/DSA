
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        h = list(hamsters)
        food = 0
        n = len(h)

        for i in range(n):
            if h[i] != 'H':
                continue

            # Already fed from left
            if i > 0 and h[i-1] == 'F':
                continue

            # Already fed from right
            if i < n-1 and h[i+1] == 'F':
                continue

            # Prefer right
            if i < n-1 and h[i+1] == '.':
                h[i+1] = 'F'
                food += 1

            # Otherwise left
            elif i > 0 and h[i-1] == '.':
                h[i-1] = 'F'
                food += 1

            else:
                return -1

        return food
