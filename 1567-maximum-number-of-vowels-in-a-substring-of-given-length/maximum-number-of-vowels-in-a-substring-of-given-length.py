class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels={"a","i","o","u","e"}

        right=k
        left=0

        curr=s[left:right]
        currmax=0
        for i in curr:
            if i in vowels:
                currmax+=1
        maxmax=currmax
        
        for right in range(k,len(s)):
            if s[left] in vowels:
                currmax-=1
            if s[right] in vowels:
                currmax+=1
            left+=1
            maxmax=max(currmax,maxmax)
        return maxmax

            

        