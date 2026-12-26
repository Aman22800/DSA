class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        for bulb in bulbs:
            if bulb in freq:
                freq[bulb]+=1
            else:
                freq[bulb]=1
        
        ans=[]
        for i in freq:
            if freq[i]%2!=0:
                ans.append(i)
        return sorted(ans)
        