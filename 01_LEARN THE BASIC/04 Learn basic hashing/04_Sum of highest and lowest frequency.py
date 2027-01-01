'''My Optimal Solution'''
class Solution:
    def SumOfelement(self, arr):
        freq = {}
        for num in arr:
            freq[num] = freq.get(num, 0)+1
        max_freq = 0

        for value in freq.values():
            if value > max_freq:
                max_freq = value

        
        min_freq = max_freq
        for value in freq.values():
            if min_freq > value:
                min_freq = value

        return max_freq+min_freq
    
a = Solution()
arr = [4, 4, 5, 5, 6]
print(a.SumOfelement(arr))