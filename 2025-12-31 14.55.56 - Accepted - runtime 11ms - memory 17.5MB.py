class Solution:
    def minOperations(self, s: str) -> int:
        count1 = 0
        for i, c in enumerate(s):
            if c != str(i % 2):
                count1 += 1
        return min(count1, len(s) - count1)