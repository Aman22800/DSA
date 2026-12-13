
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        found = 0  # Matched characters
        k = 0      # Pointer for t

        for i in s:
            # Search for current character of s in t
            while k < len(t) and i != t[k]:
                k += 1

            # Character not found
            if k == len(t):
                return False

            found += 1
            k += 1  # Move past the matched character

        return found == len(s)
