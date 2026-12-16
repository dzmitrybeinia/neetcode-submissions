class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float('+inf')
        max_result = 0
        for i in prices:
            if i < minimum:
                minimum = i
            max_result = max(max_result, i - minimum)
        return max_result

# 10,1,5,6,7,1
#      i 

# max = 0
# min = 1