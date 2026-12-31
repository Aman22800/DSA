class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq={}
        for edge in edges:
            for j in edge:
                if j in freq:
                    freq[j]+=1
                else:
                    freq[j]=1
        maxx=max(list(freq.values()))
        for i in freq:
            if freq[i]==maxx:
                return i

        