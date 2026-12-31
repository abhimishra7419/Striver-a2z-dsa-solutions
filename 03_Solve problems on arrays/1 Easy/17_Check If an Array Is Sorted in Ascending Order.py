'''My approach'''
class Solution:
    def checkingArray(self, arr):
        for i in range(1, len(arr)):
            if arr[i] < arr[i-1]:
                return False
        return True
a = Solution()
arr = [1, 3, 2, 4, 5]
print(a.checkingArray(arr))