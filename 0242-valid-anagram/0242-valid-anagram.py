class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False 
        counterDict = {}
        for i in s:
            counterDict[i]=counterDict.get(i,0)+1
        
        for j in t:
            if j in counterDict:
                counterDict[j]-=1
                if counterDict[j]==0:
                    del counterDict[j]
            else:
                return False
        return len(counterDict)==0