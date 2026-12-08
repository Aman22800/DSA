class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels=["a","i","o","u","e","A","I","O","U","E"]
        ans=""
        stack=[]
        for i in s:
            if i in vowels:
                stack.append(i)
        #print(stack)

        for i in s:
            if i in vowels:
                ans+=stack.pop()
            else:
                ans+=i
            #print(ans)
        return ans

        

        