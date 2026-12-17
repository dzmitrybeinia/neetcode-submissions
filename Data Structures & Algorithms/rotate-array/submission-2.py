class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        res = []
        n = len(nums)
        k = k % n
        def reverse(arr, start, end):
            l = start
            r = end
            while l < r:
                arr[l], arr[r] = arr[r], arr[l]
                l += 1
                r -= 1
        reverse(nums, 0, n - 1)
        reverse(nums, 0, k - 1)
        reverse(nums, k, n - 1)

