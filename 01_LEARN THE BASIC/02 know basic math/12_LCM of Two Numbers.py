'''My Brute force'''
# class Solution:
#     def LcmOfTwoNumber(self, n1, n2):
#         commonfactor = 1
#         i = 2
#         while (n1 != 1 and n2 != 1) and (i <= n1 and i <= n2):
#             while (n1%i == 0) and (n2%i == 0):
#                 commonfactor *= i
#                 n1 //= i
#                 n2 //= i
#             i += 1
#         return n1*n2*commonfactor
# a = Solution()
# print(a.LcmOfTwoNumber(1000, 1000))




'''Brute force'''
# class Solution:
#     def LCM(self, n1: int, n2: int) -> int:
#         larger = max(n1, n2)
#         smaller = min(n1, n2)
#         candidate = larger
#         while candidate % smaller != 0:
#             candidate += larger
#         return candidate
# a = Solution()
# print(a.LCM(14, 8))


'''Optimal approach'''
class Solution:
    def gcd(self, a: int, b: int) -> int:
        while b != 0:
            a, b = b, a % b
        return a

    def lcmOfTwoNumbers(self, n1: int, n2: int) -> int:
        if n1 == 0 or n2 == 0:
            return 0
        return (n1 // self.gcd(n1, n2)) * n2
a = Solution()
print(a.lcmOfTwoNumbers(14, 8))