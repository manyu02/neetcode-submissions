from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        need = Counter(t)
        window = Counter()

        required = len(need)
        formed = 0

        l = 0
        best_len = float("inf")
        best_bounds = (0, 0)

        for r in range(len(s)):
            ch = s[r]
            window[ch] += 1

            if ch in need and window[ch] == need[ch]:
                formed += 1

            while l <= r and formed == required:
                cur_len = r - l + 1
                if cur_len < best_len:
                    best_len = cur_len
                    best_bounds = (l, r)

                left_ch = s[l]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                l += 1

        if best_len == float("inf"):
            return ""
        start, end = best_bounds
        return s[start : end + 1]