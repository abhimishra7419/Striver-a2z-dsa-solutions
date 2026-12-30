'''My brute force'''
class Solution():
    def CountDivisors(self, n):
        count = 1
        for i in range(1, n//2 +1):
            if n%i == 0:
                count += 1
        return count
a = Solution()
print(a.CountDivisors(12))