class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        currmax=0
        maxx=0

        for i in gain:
            currmax+=i
            maxx=max(currmax,maxx)
        return maxx

        