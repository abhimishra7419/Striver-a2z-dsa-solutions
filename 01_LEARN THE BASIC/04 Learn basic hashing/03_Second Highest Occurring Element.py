'''My Optimal Solution'''
class Solution:
    def SecondHighest(self, arr):
        freq = {}
        for num in arr:
            freq[num] = freq.get(num, 0)+1
        max_freq = 0
        for key, value in freq.items():
            if value > max_freq:
                max_freq = value
        SecondHighest = 0
        element = -1
        for key, value in freq.items():
            if value >= SecondHighest and value < max_freq:
                SecondHighest = value
                element = key
        return element
a = Solution()
arr = [1, 1, 2, 2, 2, 3, 3, 4]
print(a.SecondHighest(arr))