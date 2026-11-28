from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # count = Counter()
        # l = 0
        # max_freq = 0
        # ans = 0

        # for r in range(len(s)):
        #     count[s[r]] += 1
        #     max_freq = max(max_freq, count[s[r]])

        #     while (r - l + 1) - max_freq > k:
        #         count[s[l]] -= 1
        #         l += 1

        #     ans = max(ans, r - l + 1)

        # return ans
        count=Counter()
        l=0
        ans=0
        most=0
        for r in range(len(s)):
            count[s[r]] += 1
            most = max(most, count[s[r]])
            while (r-l+1-most)>k:
                count[s[l]]-=1
                l+=1
            ans=max(ans,r-l+1)
        return ans

