'''My brute force'''
# class Solution():
#     def CountDivisors(self, n):
#         count = 1
#         for i in range(1, n//2 +1):
#             if n%i == 0:
#                 count += 1
#         return count
# a = Solution()
# print(a.CountDivisors(64))



'''My Optimal approach'''
class Solution:
    def CountDivisors(slef, n):
        count = 0
        i = 1
        while i*i <= n:
            if n%i == 0:
                if i*i == n:
                    count += 1
                else:
                    count += 2
            i += 1
        return count
a = Solution()
print(a.CountDivisors(64))