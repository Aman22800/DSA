class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        index=0
        right=0

        count=0
        currmax=0
        maxmax=0
        for right in nums:
            if right==1:
                currmax+=1
            elif right==0 and count<k:
                currmax+=1
                count+=1
            elif right==0 and count==k:
                for left in range(index,len(nums)):
                    if nums[left]==1:
                        currmax-=1
                    elif nums[left]==0:
                        count-=1
                        currmax-=1
                        break
                index=left+1
                currmax += 1
                count += 1
            maxmax=max(maxmax,currmax)
            print(maxmax,"--",currmax)
            
        return maxmax
            



            
        