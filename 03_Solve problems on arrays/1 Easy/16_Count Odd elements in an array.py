'''My approach'''
class Solution():
    def CountOddElements(self, arr):
        count = 0
        for num in arr:
            if num%2 != 0:
                count += 1
        return count
a = Solution()
arr = [2, 5, 8, 11, 14]
print(a.CountOddElements(arr))