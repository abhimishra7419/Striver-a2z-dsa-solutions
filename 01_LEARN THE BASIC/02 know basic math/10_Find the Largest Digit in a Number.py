'''My Optimal Solution'''
class Solution:
    def LargestNumber(self, n):
        num = n
        max_digit = float("-inf")
        while num > 0:
            curr = num % 10
            if curr > max_digit:
                max_digit = curr
            num = num // 10
        return max_digit
a = Solution()
print(a.LargestNumber(58241))