class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        r = 0
        freq = Counter(s1)
        n = len(s1)
        if n > len(s2):
            return False
        missing = n
        while r < len(s2):
            if freq[s2[r]] > 0:
                missing -= 1
            freq[s2[r]] -= 1

            if r - l + 1 > n:
                freq[s2[l]] += 1
                if freq[s2[l]] > 0:
                    missing += 1
                l += 1

            if missing == 0:
                return True

            r += 1
        return False