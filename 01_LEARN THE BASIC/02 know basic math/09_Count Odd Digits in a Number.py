'''My Optimal Solution'''
class Solution:
    def countingOddDigits(slef, n):
        if n == 0:
            return 0
        num = n
        count = 0
        while num > 0:
            if (num % 10)%2 != 0:
                count += 1
            num = num // 10
        return count
a = Solution()
print(a.countingOddDigits(45231))