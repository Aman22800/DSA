class Solution:
    def secondHighest(self, s: str) -> int:
        lar=seclar=float("-inf")

        for i in s:
            if i.isdigit():
                if int(i)>lar:
                    seclar=lar
                    lar=int(i)
                elif int(i)>seclar and int(i)<lar:
                    seclar=int(i)
            #print(i,"---",seclar)
        return seclar if seclar != float("-inf") else -1

        