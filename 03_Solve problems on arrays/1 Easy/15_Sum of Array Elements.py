'''My approach'''
class Solution():
    def SumOfArray(self, arr):
        sum = 0
        for num in arr:
            sum += num
        return sum
a = Solution()
arr = [1, 2, 3, 4, 5]
print(a.SumOfArray(arr))