class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        maxx=max(candies)
        arr=[]
        for i in candies:
            if i+extraCandies>=maxx:
                arr.append(True)
            else:
                arr.append(False)
        return arr

        