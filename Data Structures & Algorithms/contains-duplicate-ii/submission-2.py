class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l = 0
        r = 0
        duplicates = set()
        while r < len(nums):
            if nums[r] in duplicates:
                return True
            duplicates.add(nums[r])
            if r - l == k:
                duplicates.remove(nums[l])
                l += 1
            r += 1
        return False

