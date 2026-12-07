
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        food = 0

        for i in range(len(hamsters)):
            if hamsters[i] != 'H':
                continue

            # Already fed by left bucket
            if i > 0 and hamsters[i-1] == 'F':
                continue

            # Already fed by right bucket
            if i < len(hamsters)-1 and hamsters[i+1] == 'F':
                continue

            # Prefer placing bucket on right
            if i < len(hamsters)-1 and hamsters[i+1] == '.':
                hamsters[i+1] = 'F'
                food += 1

            # Otherwise place bucket on left
            elif i > 0 and hamsters[i-1] == '.':
                hamsters[i-1] = 'F'
                food += 1

            # No possible position
            else:
                return -1

        return food
