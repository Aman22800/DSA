class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(n**0.5)
        # arr=[False]+[False]*n
        # #print(arr)
        # round=0
        # while round<n:
        #     round+=1
        #     for index in range(1,len(arr)):
        #         if index%round==0:
        #             arr[index]=not arr[index]
            
        #     #print(arr)
        # return sum(arr)
        
