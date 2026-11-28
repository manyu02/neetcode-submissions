from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        count1=Counter(s1)
        a=len(s1)
        for i in range(len(s2)-a+1):
            if s2[i] in set(s1):
                count2=Counter(s2[i:i+a])
                if count1==count2:
                    return True 
        return False

        