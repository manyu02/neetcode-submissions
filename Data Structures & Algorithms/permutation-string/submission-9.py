from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)
        if m > n:
            return False

        s1_count = [0] * 26
        win_count = [0] * 26

        for i in range(m):
            s1_count[ord(s1[i]) - ord('a')] += 1
            win_count[ord(s2[i]) - ord('a')] += 1

        matches = sum(1 for i in range(26) if s1_count[i] == win_count[i])
        if matches == 26:
            return True

        for r in range(m, n):
            in_idx = ord(s2[r]) - ord('a')
            win_count[in_idx] += 1
            if win_count[in_idx] == s1_count[in_idx]:
                matches += 1
            elif win_count[in_idx] - 1 == s1_count[in_idx]:
                matches -= 1

            out_idx = ord(s2[r - m]) - ord('a')
            win_count[out_idx] -= 1
            if win_count[out_idx] == s1_count[out_idx]:
                matches += 1
            elif win_count[out_idx] + 1 == s1_count[out_idx]:
                matches -= 1

            if matches == 26:
                return True

        return False
        
        # count1=Counter(s1)
        # a=len(s1)
        # for i in range(len(s2)-a+1):
        #     if s2[i] in s1:
        #         count2=Counter(s2[i:i+a])
        #         if count1==count2:
        #             return True 
        # return False

        