class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for i in arr:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        print(freq)

        count=0
        for j in freq:
            if freq[j]==1:
                count+=1
                if count==k:
                    return j
        return ""
            

        