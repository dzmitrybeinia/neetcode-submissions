class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)
        l = 0
        r = 1
        while r < len(nums):
            while r < len(nums) and nums[r] == nums[l]:
                r += 1
            if r == len(nums):
                break
            if r - l == 1:
                l = r
                r += 1
            else:
                l += 1
                nums[l] = nums[r]
        return l + 1




#  [1,1]
#   l 
#       r
