class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        max_area=float('-inf')

        while left<right:
            width=right-left
            heights=min(height[left],height[right])
            area=width*heights
            max_area=max(max_area,area)

            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return max_area


        