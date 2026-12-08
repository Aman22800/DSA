class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        min_avg=float("inf")
        last=sum(nums)
        left=0
        ans=0
        for i in range(len(nums)):
            left+=nums[i]
            left_avg=left//(i+1)

            last-=nums[i]
            if len(nums)-(i+1):
                last_avg=last//(len(nums)-(i+1))
            else:
                last_avg=0

            n=abs(left_avg-last_avg)


            if min_avg>n:
                min_avg=n
                ans=i
            #print(n)
        return ans



        