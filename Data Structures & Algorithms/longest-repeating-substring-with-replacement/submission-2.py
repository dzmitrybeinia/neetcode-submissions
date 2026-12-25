class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        max_freq = 0
        freq = defaultdict(int)
        res = 0
        while r < len(s):
            freq[s[r]] += 1
            if freq[s[r]] > max_freq:
                max_freq = freq[s[r]]
            while r - l + 1 > max_freq + k:
                freq[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res



# AAABABB
# l
#      r

# max = 5
# [
#     A:4
#     B:2
# ]
# max_freq = 4

# k = 1