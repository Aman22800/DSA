class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        summ=sum(nums)
        left=0
        right=summ
        for num in range(len(nums)):
            if num==0:
                right=summ-nums[num]
            elif num==len(nums)-1:
                right=0
                left=summ-nums[num]
            else:
                left+=nums[num-1]
                right=summ-left-nums[num]
            if left==right:
                return num
        return -1



        