class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        index=0
        right=0
        currmax=0
        maxmax=0
        found=False
        for right in range(len(nums)):
            if nums[right]==1:
                currmax+=1
            elif nums[right]==0 and found==False:
                found=True
                currmax+=1
            else:
    
                for left in range(index,right+1):
                    if nums[left]==1:
                        currmax-=1
                    elif nums[left]==0:
                        currmax-=1
                        break
                index=left+1
                found=True
                currmax+=1
            maxmax=max(maxmax,currmax)
        return maxmax-1


                
        