class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for i in s:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        # print(freq)
        # print(len(freq))
        L=sorted(list(freq.values()))
        ans=0
        i=0
        #print(L)
        length=len(freq)
        while length>k:
            ans+=L[i]
            i+=1
            length-=1
        return ans
            




        