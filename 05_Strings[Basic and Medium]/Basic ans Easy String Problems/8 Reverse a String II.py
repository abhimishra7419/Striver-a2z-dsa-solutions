'''Optimal Solution'''
class Solution:
    def reverseString(self, s: list[str]) -> None:
        left, right = 0, len(s) - 1
        
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
a = Solution()
s = ["h", "e" ,"l" ,"l" ,"o"]
a.reverseString(s)
print(s)