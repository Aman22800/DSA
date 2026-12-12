class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        new_num=[]
        for i in nums:
            if i<0:
                new_num.append(abs(i))
            else:
                new_num.append(i)
        new_num.sort()
        print(new_num)
        return new_num[-1]*new_num[-2]*10**5





        
        