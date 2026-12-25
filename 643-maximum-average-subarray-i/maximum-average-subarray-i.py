class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left=0
        right=k

        currsum=maxsum=sum(nums[:k])
        for right in range(k,len(nums)):
            currsum+=nums[right]
            currsum-=nums[left]
            maxsum=max(currsum,maxsum)
            left+=1
        return maxsum/k

        
        


            


        