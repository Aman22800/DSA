class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        food=0
        hamsters = list(hamsters)
        if hamsters[-1]=="H":
            if len(hamsters)>1:
                if hamsters[-2]==".":
                    hamsters[-2]="F"
                    food+=1
                else:
                    return -1
            else:
                return -1
        for i in range(len(hamsters)-1):
            if i==0 and hamsters[i]=="H":
                if hamsters[i+1]==".":
                    hamsters[i+1]="F"
                    food+=1
                elif hamsters[i+1]=="F":
                    continue
                else:
                    return -1
            

            elif hamsters[i]=="H":
                if hamsters[i-1]=="F":
                    continue
                elif hamsters[i+1]=="F":
                    continue
                elif hamsters[i+1]==".":
                    hamsters[i+1]="F"
                    food+=1
                elif hamsters[i-1]==".":
                    hamsters[i-1]="F"
                    food+=1
                else:
                    return -1
            #print(hamsters)
        return food




        