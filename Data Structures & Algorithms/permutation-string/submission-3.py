class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l = 0
        r = 0
        s1_freq = defaultdict(int)
        s2_freq = defaultdict(int)
        while r < len(s1):
            s1_freq[s1[r]] += 1
            s2_freq[s2[r]] += 1
            r += 1
        if s1_freq == s2_freq:
            return True
        while r < len(s2):
            s2_freq[s2[r]] += 1
            s2_freq[s2[l]] -= 1
            if s2_freq[s2[l]] == 0:
                del s2_freq[s2[l]] 
            r += 1
            l += 1
            if s1_freq == s2_freq:
                return True
        return False