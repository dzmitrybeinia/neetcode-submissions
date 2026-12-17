class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        res = []
        n = len(nums)
        k = k % n
        for i in range(n - k, n):
            res.append(nums[i])
        for i in range(n - k):
            res.append(nums[i])
        for i in range(n):
            nums[i] = res[i]

