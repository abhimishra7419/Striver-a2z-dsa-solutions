'''My Brutel force'''
# class Solution:
#     def countPrime(self, N):
#         count = 0
#         for i in range(2, N):
#             prime = True
#             for j in range(2, i):
#                 if i % j == 0:
#                     prime = False
#                     break
#             if prime:
#                 count += 1
#         return count
# a = Solution()
# print(a.countPrime(6))

'''better approach'''
# class Solution:
#     def ifprime(self, num):
#         divcount = 0
#         d = 1
#         while d*d <= num:
#             if num % d == 0:
#                 divcount += 1
#                 partner = num // d

#                 if partner != d:
#                     divcount += 1
#             d += 1
#         return divcount == 2
    
#     def countPrime(self, N):
#         count = 0
#         for i in range(2, N+1):
#             if self.ifprime(i):
#                 count += 1
#         return count
# a = Solution()
# print(a.countPrime(10))


'''My Optimal Solution'''
class Solution:
    def ifprime(slef, n):
        if n < 2:
            return 0
        prime = [True] * (n + 1)
        prime[0] = False
        prime[1] = False

        p = 2
        while p*p <= n:
            if prime[p]:
                for factor in range(p, (n//p)+1):
                    multiple = p*factor
                    prime[multiple] = False
            p += 1

        primecount = 0
        for i in range(2, n+1):
            if prime[i]:
                primecount += 1
        return primecount
a = Solution()
print(a.ifprime(10))