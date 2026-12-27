class Solution:
    def hammingWeight(self, n: int) -> int:

        result = 0
        while n > 0:
            n = n - 2 ** (int)(math.log2(n)//math.log2(2)) # x = log(n)/log(2)
            result += 1
        return result 
